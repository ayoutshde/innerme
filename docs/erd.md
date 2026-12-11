# InnerMe — ERD

`explore/models.py` болон Django-гийн `auth.User` загвар. DBML хувилбар нь [`erd.dbml`](erd.dbml).

```mermaid
erDiagram
    USER |o--o{ ENTRY : "entries"
    USER ||--o{ QUIZRESULT : "results"
    ENTRY ||--o| REFLECTION : "reflection"
    USER ||--o{ AIUSAGE : "ai_usage"

    USER {
        integer id PK
        varchar password "128"
        timestamptz last_login "null"
        boolean is_superuser
        varchar username UK "150"
        varchar first_name "150"
        varchar last_name "150"
        varchar email "254"
        boolean is_staff
        boolean is_active
        timestamptz date_joined
    }

    ENTRY {
        bigint id PK
        integer user_id FK "null, CASCADE"
        smallint mood "1-5"
        date day
        varchar note "800, хоосон байж болно"
        json tags "жагсаалт"
        timestamptz created "auto_now_add"
    }

    QUIZRESULT {
        bigint id PK
        integer user_id FK "CASCADE"
        varchar code "4"
        timestamptz created "auto_now_add"
    }

    REFLECTION {
        bigint id PK
        bigint entry_id FK,UK "OneToOne, CASCADE"
        text text
        timestamptz created "auto_now_add"
        timestamptz updated "auto_now"
    }

    AIUSAGE {
        bigint id PK
        integer user_id FK "CASCADE"
        date day "user+day UK"
        smallint count "default 0"
    }
```

**Холбоосууд:**
- **User → Entry (1:N):** `Entry.user` нь хоосон (null) байж болно, тиймээс `|o`. Хэрэглэгч устахад түүний тэмдэглэлүүд хамт устна (CASCADE).
- **User → QuizResult (1:N):** Хэрэглэгч устахад түүний тестийн үр дүнгүүд хамт устна.
- **Entry → Reflection (1:0..1):** Тэмдэглэл бүр хамгийн ихдээ нэг эргэцүүлэлтэй. Тэмдэглэл устахад эргэцүүлэл нь хамт устна.
- **User → AIUsage (1:N):** Хэрэглэгч бүр өдөр бүрт нэг тоолууртай (`user`+`day` давтагдашгүй). Хэрэглэгч устахад тоолуур нь хамт устна.

## Талбаруудын тайлбар

### User (`auth_user`)

Django-гийн суурь хэрэглэгчийн загвар. InnerMe-д `username`, `email`, `password`-ыг л ашигладаг.

| Талбар | Төрөл | Тайлбар |
|---|---|---|
| `id` | integer, PK | Автоматаар өсөх дугаар |
| `password` | varchar(128) | Нууц үгийн hash. `demo` хэрэглэгчийнх `!`-ээр эхэлдэг тул түүгээр нэвтрэх боломжгүй |
| `last_login` | timestamptz, null | Сүүлд нэвтэрсэн хугацаа |
| `is_superuser` | boolean | Бүх эрхтэй эсэх |
| `username` | varchar(150), unique | Нэвтрэх нэр: жижиг үсгээр бичсэн имэйл эсвэл `+976XXXXXXXX` утасны дугаар |
| `first_name` | varchar(150) | Нэр (InnerMe-д ашиглагддаггүй) |
| `last_name` | varchar(150) | Овог (InnerMe-д ашиглагддаггүй) |
| `email` | varchar(254) | Имэйлээр бүртгүүлсэн бол имэйл, утсаар бүртгүүлсэн бол хоосон |
| `is_staff` | boolean | `/admin/` руу нэвтрэх эрхтэй эсэх |
| `is_active` | boolean | Бүртгэл идэвхтэй эсэх |
| `date_joined` | timestamptz | Бүртгүүлсэн хугацаа |

### Entry (`explore_entry`)

Мэдрэмжийн тэмдэглэл. Эрэмбэ нь `-day`, `-pk`.

| Талбар | Төрөл | Тайлбар |
|---|---|---|
| `id` | bigint, PK | Автоматаар өсөх дугаар |
| `user` | FK → User, null | Тэмдэглэлийн эзэн. Формоор засагдахгүй (`editable=False`), `related_name="entries"` |
| `mood` | smallint (1–5) | Мэдрэмж: 5 Маш таатай, 4 Таатай, 3 Дундаж, 2 Таагүй, 1 Маш таагүй (`data.MOODS`) |
| `day` | date | Тэмдэглэлийн өдөр. Ирээдүйн огноо оруулахыг форм хориглоно |
| `note` | varchar(800) | Чөлөөт бичвэр, хоосон байж болно |
| `tags` | json | `data.TAGS`-аас сонгосон шошгуудын жагсаалт. Анхны утга нь `[]` |
| `created` | timestamptz | Үүсгэсэн хугацаа (автоматаар) |

### QuizResult (`explore_quizresult`)

Нэвтэрсэн хэрэглэгч тестийн 20 асуултад бүгдэд нь хариулахад үүснэ. Эрэмбэ нь `-created`.

| Талбар | Төрөл | Тайлбар |
|---|---|---|
| `id` | bigint, PK | Автоматаар өсөх дугаар |
| `user` | FK → User | Тестийг өгсөн хэрэглэгч, `related_name="results"` |
| `code` | varchar(4) | Зан төлөвийн 4 үсэгт код, жишээ нь `INFP` |
| `created` | timestamptz | Тест дууссан хугацаа (автоматаар) |

### Reflection (`explore_reflection`)

Тэмдэглэлд өгсөн AI (Gemini) хариу. Эрэмбэ нь `-created`. Дахин хүсэхэд шинэ мөр нэмэхгүй, одоо байгааг нь шинэчилнэ.

| Талбар | Төрөл | Тайлбар |
|---|---|---|
| `id` | bigint, PK | Автоматаар өсөх дугаар |
| `entry` | OneToOne → Entry | Харгалзах тэмдэглэл (unique), `related_name="reflection"` |
| `text` | text | AI-ийн 2–3 өгүүлбэр дүгнэлт ба нэг жижиг санал |
| `created` | timestamptz | Анх үүсгэсэн хугацаа (автоматаар) |
| `updated` | timestamptz | Сүүлд шинэчилсэн хугацаа (хадгалах бүрд автоматаар) |

### AIUsage (`explore_aiusage`)

Хэрэглэгч өдөрт хэдэн удаа AI санал хүссэнийг тоолно (өдрийн 10 удаагийн хязгаарт). Эрэмбэ нь `-day`, `user`.

| Талбар | Төрөл | Тайлбар |
|---|---|---|
| `id` | bigint, PK | Автоматаар өсөх дугаар |
| `user` | FK → User | Тоолуурын эзэн, `related_name="ai_usage"` |
| `day` | date | Тоолж буй өдөр. `user`+`day` хослол давтагдашгүй (`unique_ai_usage_per_day`) |
| `count` | smallint | Тухайн өдөр API руу илгээсэн оролдлогын тоо (амжилтгүй нь ч орно). Анхны утга нь `0` |
