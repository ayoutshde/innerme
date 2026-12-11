## 1. Нүүр хуудас

| | |
|---|---|
| **Их сургууль / сургууль** | [ЭНД БИЧНЭ: сургуулийн нэр] |
| **Хичээл** | F.CSM344 Веб ба хиймэл оюун |
| **Даалгавар** | Бие даалт №2 — InnerMe |
| **Оюутны нэр** | [ЭНД БИЧНЭ: овог, нэр] |
| **Оюутны ID** | [ЭНД БИЧНЭ: оюутны код] |
| **Багш** | [ЭНД БИЧНЭ: багшийн нэр] |
| **Илгээсэн огноо** | [ЭНД БИЧНЭ: огноо] |

---

## 2. Удиртгал

### 2.1 Зорилго

InnerMe бол хэрэглэгч өөрийгөө танихад туслах монгол хэлтэй вэб апп. Энэ нь зан төлөвийн тест, 16 төрлийн лавлах, зурхайн сонирхлын агуулга, өдөр тутмын мэдрэмжийн тэмдэглэлийг нэг дор цуглуулсан. Сайтын footer дээр бичсэнчлэн энэ нь албан ёсны MBTI үнэлгээ эсвэл эмнэлгийн оношилгоо биш, оюутны төсөл юм.

Бие даалт №2-ын зорилго нь өмнөх бие даалтаар бүтээсэн Django аппыг дараах байдлаар өргөжүүлэх:

- Өгөгдлийн загварыг өргөжүүлэх (тестийн үр дүн, AI сэтгэгдэл, AI хэрэглээний тоолуур).
- Админ самбар ба demo өгөгдөл нэмэх.
- Vercel + PostgreSQL (Supabase) дээр байршуулахад бэлтгэх.
- Хиймэл оюун (Google Gemini API)-г бодит хэрэглээнд нэгтгэх.
- Системийн шинжилгээ, баримт бичгийг (ERD, sitemap, тайлан) бүрдүүлэх.

[ЭНД БИЧНЭ: багшийн өгсөн даалгаврын шаардлагыг өөрийн үгээр нэмж бичих]

### 2.2 Бие даалт №1-ийн товч дүгнэлт

Репозиторын түүхээр (2026-11-13-ны `09b3759` … `37acf70` commit-ууд) өмнөх бие даалтын төгсгөлд дараах зүйлс бэлэн байсан:

- **Зан төлөвийн тест:** 20 асуулт, 7 түвшний хариулт. Хариултыг session-д хадгалж, асуултуудын хооронд урагш, хойш шилжиж, дахин эхлүүлэх боломжтой. `data.score()` нь 4 тэнхлэгийн оноо болон 4 үсэгт кодыг тооцдог.
- **16 зан төлөвийн лавлах:** код, нэр, тайлбараар хайх ба төрөл бүрийн дэлгэрэнгүй хуудас.
- **Зурхай:** сар, өдрөөр ордоо олох, 12 ордын элемент, захирагч гараг, зохицлын дэлгэрэнгүй.
- **Мэдрэмжийн тэмдэглэл:** CRUD, огноогоор шүүх, долоо хоногийн тойм.
- **Бүртгэл:** имэйл эсвэл утасны дугаараар бүртгүүлж нэвтрэх, тэмдэглэлийг хэрэглэгчийн бүртгэлтэй холбох.
- **Байршуулалт:** `vercel.json`, WhiteNoise, `DATABASE_URL`-аар PostgreSQL-д холбогдох тохиргоо.
- **Интерфейс:** Figma дизайн дээр суурилсан responsive CSS, 12 автомат тест.

[ЭНД БИЧНЭ: Бие даалт №1-д авсан үнэлгээ, багшийн санал, №1-д яг аль хэсэг багтсаныг баталгаажуулах]

### 2.3 Энэ даалгаварт хийсэн ажил

| Алхам | Хийсэн ажил | Commit |
|---|---|---|
| 1 | `QuizResult`, `Reflection` загвар, migration `0003`. Нэвтэрсэн хэрэглэгчийн тестийн үр дүнг хадгалах | `ee04d18` |
| 2 | Django admin, `demo.json` fixture, Vercel/Supabase-д зориулсан тохиргоо (`SECURE_PROXY_SSL_HEADER`, `CSRF_TRUSTED_ORIGINS`, `prepare_threshold`, `MEDIA_*`) | `e8504c0` |
| 3 | Цэстэй 404 хуудас (`handler404`) | `05dc171` |
| 4 | AI модуль: тэмдэглэлд AI-ийн дүгнэлт ба санал (эхэндээ Claude API) | `de5247e` |
| 5 | ERD (DBML, Mermaid), sitemap | `2f131a7` |
| 6 | Тайлан ба README | `a7ac30f`, `16cace8` |
| 7 | AI-г Gemini API (`gemini-3.5-flash-lite`) руу шилжүүлж, өдрийн хязгаар (`AIUsage`, migration `0004`) нэмсэн. Тестийн асуултуудыг шинэчилсэн | `fd4713c` |
| 8 | Шаардлагатай тулгаж засварласан: `EntryForm`-ыг `ModelForm` болгосон, `Entry.__str__`, `Reflection`/`AIUsage`-ийн `Meta.ordering` (migration `0005`), `AIUsage`-ийн admin, `truncatewords` filter | энэ хувилбар |

Автомат тестийн тоо 12-оос 27 болж өссөн.

---

## 3. Өмнөх ажлын тойм

Сайтын «Тухай» хуудсанд (`explore/templates/explore/about.html:5`) загварын судалгаанд дараах хоёр сайтыг ашигласан гэж бичсэн. Тайлбарыг та өөрөө нөхнө:

| № | Сайт | Холбоос | Судалсан зүйл | InnerMe-д авсан санаа |
|---|---|---|---|---|
| 1 | 16Personalities | https://www.16personalities.com/personality-types | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| 2 | Astro.com | https://www.astro.com/horoscope | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| 3 | [ЭНД БИЧНЭ: мэдрэмжийн тэмдэглэлийн апп эсвэл бусад сайт] | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| 4 | [ЭНД БИЧНЭ: AI-тай ижил төстэй үйлчилгээ] | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |

[ЭНД БИЧНЭ: судалсан сайтуудын давуу, сул талын товч харьцуулалт]

---

## 4. Дизайны харьцуулалт

Figma дизайнтай харьцуулсан хүснэгт. «Одоогийн байдал» баганыг `explore/templates/explore/*.html`-ийн одоогийн кодоос бөглөсөн. Figma-тай холбоотой баганыг та өөрөө нөхнө.

| Хуудас / Элемент | Өмнөх дизайн (Figma) | Одоогийн байдал | Өөрчилсөн эсэх | Шалтгаан |
|---|---|---|---|---|
| `base.html` — толгой, цэс, footer | [ЭНД БИЧНЭ] | Лого, 6 цэс (Нүүр, Тест, Зан төлөв, Зурхай, Мэдрэмж, Миний тэмдэглэл), нэвтрэлтээс хамаарч «Нэвтрэх/Бүртгүүлэх» эсвэл «Гарах» товч. 720px-ээс жижиг дэлгэцэнд «Цэс» товчны ард нуугдана. Flash мессеж, 2 баганатай footer | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| `home.html` — Нүүр | [ЭНД БИЧНЭ] | Hero (2 товч, SVG хөрөг), «Өөрөөсөө эхлэх гурван зам» 3 карт, 12 ордын товч, 4 төрлийн карт, 5 мэдрэмжийн хурдан сонголт | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| `quiz.html` — Тест | [ЭНД БИЧНЭ] | «Асуулт N / 20» явц, 7 тойрог бүхий хэмжүүр (дунд руугаа жижгэрдэг), тойрог дээр дарахад шууд илгээгдэнэ, «Буцах» товч | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| `result.html` — Үр дүн | [ЭНД БИЧНЭ] | Код ба нэр, 4 тэнхлэгийн хувь, тэнцсэн тэнхлэгийн тайлбар, дэлгэрэнгүй хэсгүүд, «Дахин тест өгөх» | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| `types.html` — Зан төлөв | [ЭНД БИЧНЭ] | Хайлтын талбар ба олдсон тоо, 4 баганатай картын тор | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| `type_card.html` — Төрлийн карт | [ЭНД БИЧНЭ] | Өнгөт дэвсгэр дээр медаль ба зураг, код, нэр, «Дэлгэрэнгүй» холбоос | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| `detail.html` — Төрлийн дэлгэрэнгүй | [ЭНД БИЧНЭ] | Hero (код, нэр, тайлбар), дэлгэрэнгүй хэсгүүд, нэг үсгээр ялгаатай 3 төрлийн карт | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| `zodiac.html` — Зурхай | [ЭНД БИЧНЭ] | Сар, өдөр сонгох форм, ордын дэлгэрэнгүй (элементийн зохицол, өмнөх/дараах орд), 4 элемент, 12 ордын карт | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| `mood.html` — Мэдрэмж тэмдэглэх/засах | [ЭНД БИЧНЭ] | 5 мэдрэмжийн зурагтай сонголт, 6 шошго, бичвэр, огноо. Хажууд нь «Яагаад тэмдэглэх вэ?» карт | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| `journal.html` — Миний тэмдэглэл | [ЭНД БИЧНЭ] | Долоо хоногийн 7 нүдтэй тойм, огнооны шүүлтүүр, 3 статистик, тэмдэглэлийн жагсаалт (Засах, Устгах). №2-т «AI санал» товч ба AI сэтгэгдлийн карт нэмсэн | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| `delete.html` — Устгах баталгаажуулалт | [ЭНД БИЧНЭ] | Огноо ба мэдрэмж, «Устгах» (улаан) ба «Буцах» товч | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| `login.html` — Нэвтрэх | [ЭНД БИЧНЭ] | Имэйл/утас ба нууц үгийн талбар, алдааны мессеж, «Шинээр бүртгүүлэх» холбоос | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| `signup.html` — Бүртгүүлэх | [ЭНД БИЧНЭ] | Имэйл/утас, нууц үг × 2 («Дор хаяж 8 тэмдэгт»), «Нэвтрэх» холбоос | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| `about.html` — Тухай | [ЭНД БИЧНЭ] | Hero, 3 карт (Зан төлөв, Зурхай, Мэдрэмж), «Загварын судалгаа» хэсэг | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |
| `404.html` — Олдоогүй хуудас | [ЭНД БИЧНЭ] | №2-т шинээр нэмсэн: «404», «Хуудас олдсонгүй» гарчиг, «Нүүр хуудас руу буцах» товч, бүтэн цэс | [ЭНД БИЧНЭ] | [ЭНД БИЧНЭ] |

[SCREENSHOT: Figma дизайн ба одоогийн хуудсыг зэрэгцүүлсэн зураг (хуудас бүрээр)]

---

## 5. Системийн шинжилгээ

### 5.1 Функциональ шаардлага

| № | Шаардлага | Хэрэгжүүлсэн газар |
|---|---|---|
| FR-1 | Хэрэглэгч имэйл эсвэл утасны дугаараар бүртгүүлж, нэвтэрч, гарах | `/signup/`, `/login/`, `/logout/` — `explore/forms.py`, `explore/views.py:122-151` |
| FR-2 | 20 асуулттай зан төлөвийн тест өгч, 4 үсэгт код ба тайлбар авах. Асуултын хооронд урагш, хойш шилжиж, тестийг дахин эхлүүлэх | `/test/`, `/test/result/` — `views.quiz`, `views.result` |
| FR-3 | Нэвтэрсэн хэрэглэгчийн тестийн үр дүнг хадгалах | `QuizResult` загвар, `explore/views.py:50-56` |
| FR-4 | 16 зан төлөвийг жагсааж, код, нэр, тайлбараар хайх. Төрөл бүрийн дэлгэрэнгүй хуудас | `/types/`, `/types/<code>/` |
| FR-5 | Төрсөн сар, өдрөөр зурхайн ордоо олох, орд бүрийн дэлгэрэнгүйг харах | `/zodiac/` |
| FR-6 | Мэдрэмжийн тэмдэглэл үүсгэх, харах, засах, устгах (CRUD) | `/mood/`, `/journal/`, `/journal/<pk>/edit/`, `/journal/<pk>/delete/` |
| FR-7 | Тэмдэглэлийг огнооны хязгаараар шүүх, долоо хоногийн тойм ба статистик харах | `views.journal` |
| FR-8 | Тэмдэглэл дээр AI-аас богино дүгнэлт ба санал авч хадгалах. Хэрэглэгч бүр өдөрт 10 удаа хүртэл | `/journal/<pk>/reflect/`, `explore/ai.py`, `Reflection`, `AIUsage` загвар |
| FR-9 | Админ бүх өгөгдлийг харах, шүүх, хайх | `/admin/`, `explore/admin.py` |
| FR-10 | Олдоогүй хуудсанд цэстэй, ойлгомжтой 404 хуудас харуулах | `handler404`, `explore/templates/explore/404.html` |

### 5.2 Функциональ бус шаардлага

| Ангилал | Шаардлага | Хэрхэн хангасан |
|---|---|---|
| Аюулгүй байдал | Хэрэглэгч зөвхөн өөрийн тэмдэглэлийг харж, өөрчилнө | Бүх хандалт `own_entries()` (`views.py:114-115`)-ээр шүүгдэнэ. Бусдынх 404 буцаана |
| Аюулгүй байдал | POST хүсэлт CSRF токентой байна. Гадагш чиглүүлэх (open redirect) боломжгүй | `CsrfViewMiddleware`, `{% csrf_token %}`, `safe_next()` (`views.py:117-120`) |
| Аюулгүй байдал | Нууц утгууд кодонд бичигдэхгүй | `DJANGO_SECRET_KEY`, `DATABASE_URL`, `GEMINI_API_KEY`-ийг орчны хувьсагчаас уншина. `DEBUG=0` үед түлхүүргүй бол програм асахгүй (`settings.py:7-11`) |
| Аюулгүй байдал | Сул нууц үгийг хүлээж авахгүй | Django-гийн 4 password validator (`settings.py:58-62`) |
| Найдвартай байдал | AI ажиллахгүй үед апп эвдрэхгүй | 15 секундийн timeout, алдааг барьж хэрэглэгчид мессеж харуулна (`views.py:230-237`) |
| Гүйцэтгэл | Журналын хуудас тэмдэглэл бүрт нэмэлт query хийхгүй | `select_related("reflection")` (`views.py:175`) |
| Зардал | AI-ийн үнэгүй quota-г нэг хэрэглэгч дуусгахгүй | Хэрэглэгч бүрт өдөрт 10 удаа (`AI_DAILY_LIMIT`, `AIUsage`, `views.py:226-230`) |
| Гүйцэтгэл | Serverless орчинд DB холболт хуримтлагдахгүй | `conn_max_age=0`, pooler-т зориулсан тохиргоо (`settings.py:47-55`) |
| Responsive | 360px-ээс том дэлгэц дээр зөв харагдана | `@media` 950/720/360px (`style.css:101-103`) |
| Хүртээмж | Гараар болон дэлгэц уншигчаар ашиглах боломжтой | «Агуулга руу алгасах» холбоос, `aria-current`, `aria-expanded`, Esc товчоор цэс хаах (`ui.js:10-15`), `prefers-reduced-motion` |
| Хэл ба цаг | Монгол хэл, Улаанбаатарын цаг | `LANGUAGE_CODE = "mn"`, `TIME_ZONE = "Asia/Ulaanbaatar"` |
| Засвар үйлчилгээ | Гол урсгалууд автомат тесттэй | `explore/tests.py`: 27 тест |

### 5.3 Сайтын бүтэц (Sitemap)

Сайтын бүх URL-ийг [`docs/sitemap.md`](sitemap.md)-д Mermaid flowchart ба хүснэгтээр харуулсан. Хуудсууд гурван бүлэгт хуваагдана:

- **Нийтийн хуудсууд:** нүүр, тест ба үр дүн, зан төлөвийн төрлүүд, зурхай, тухай, бүртгүүлэх, нэвтрэх. Тест нийтэд нээлттэй боловч нэвтэрсэн хэрэглэгчийн үр дүнг л хадгална (FR-3).
- **Нэвтрэх шаардлагатай хуудсууд:** `/mood/`, `/journal/`, засах, устгах, AI санал. Нэвтрээгүй хэрэглэгчийг `/login/?next=…` руу чиглүүлж, нэвтэрсний дараа анх хүссэн хуудас руу нь буцаана.
- **Admin:** `/admin/`, зөвхөн `is_staff=True` хэрэглэгчид.

Sitemap-ийн сумнууд POST хийсний дараах redirect-үүдийг харуулдаг (Post/Redirect/Get загвар). Жишээ нь тэмдэглэл хадгалах, устгах, AI санал авсны дараа бүгд `/journal/` руу буцна. Ингэснээр хуудсыг refresh хийхэд форм дахин илгээгдэхгүй.

[SCREENSHOT: docs/sitemap.md-ийн Mermaid flowchart-ийн зураг]

### 5.4 Өгөгдлийн загвар (ERD)

ERD-г [`docs/erd.md`](erd.md) (Mermaid) ба [`docs/erd.dbml`](erd.dbml) (dbdiagram.io)-д зурсан. 5 хүснэгт (`User` + 4 загвар) ба 4 холбоос бий:

- **User → Entry (1:N):** Нэг хэрэглэгч олон тэмдэглэлтэй. Хэрэглэгч устахад тэмдэглэлүүд нь хамт устна (CASCADE).
- **User → QuizResult (1:N):** Нэг хэрэглэгч тестийг олон удаа өгч болох тул бүх үр дүн хадгалагдана.
- **Entry → Reflection (1:0..1):** Тэмдэглэл бүр хамгийн ихдээ нэг AI сэтгэгдэлтэй. Дахин хүсэхэд шинэ мөр нэмэхгүй, одоо байгааг нь шинэчилнэ.
- **User → AIUsage (1:N):** Хэрэглэгч бүр өдөр бүрт нэг тоолууртай (`user`+`day` давтагдашгүй).

Тестийн асуулт, 16 төрөл, зурхайн мэдээлэл зэрэг өөрчлөгддөггүй агуулга DB-д биш, `explore/data.py`-д Python тогтмол утгаар хадгалагдсан. Харин хэрэглэгчийн үүсгэдэг өгөгдөл л DB-д орно.

[SCREENSHOT: dbdiagram.io дээр docs/erd.dbml-ийг буулгасан ERD]

---

## 6. Төслийн бүтэц

### 6.1 Хавтасны бүтэц

```text
innerme/
├── config/                  # Django төслийн тохиргоо
│   ├── settings.py          # env-ээс уншдаг тохиргоо, DB сонголт, static, CSRF
│   ├── urls.py              # /admin/ + explore.urls, handler404
│   ├── wsgi.py              # WSGI app; Vercel дээр асахдаа migrate хийнэ
│   └── asgi.py
├── explore/                 # Гол app
│   ├── models.py            # Entry, QuizResult, Reflection, AIUsage
│   ├── views.py             # Бүх хуудасны view
│   ├── forms.py             # EntryForm (ModelForm), SignupForm, LoginForm
│   ├── urls.py              # 15 URL, namespace "explore"
│   ├── admin.py             # 4 загварын admin бүртгэл
│   ├── ai.py                # Gemini API-тай ажиллах модуль
│   ├── data.py              # Тест, 16 төрөл, зурхай, мэдрэмжийн тогтмол өгөгдөл
│   ├── tests.py             # 27 тест
│   ├── fixtures/demo.json   # Demo өгөгдөл (loaddata demo)
│   ├── migrations/          # 0001 … 0005 (5 migration)
│   ├── templates/explore/   # base.html + 14 хуудас/хэсэг
│   └── static/explore/      # style.css, ui.js, art/ (97 SVG зураг)
├── docs/                    # erd.dbml, erd.md, sitemap.md, report.md
├── manage.py
├── requirements.txt
└── vercel.json
```

`.env`, `db.sqlite3`, `.venv/`, `staticfiles/` нь `.gitignore`-д орсон тул репод ордоггүй.

### 6.2 Ашигласан технологи

| Технологи | Үүрэг | Төсөлд хэрхэн ашигласан |
|---|---|---|
| **Django 5.2** | Веб фреймворк | ORM, migration, auth, sessions, messages, admin, template engine, форм шалгалт |
| **WhiteNoise** | Static файл үйлчлэх | Тусдаа static сервергүйгээр CSS/JS/SVG-г Django өөрөө үйлчилнэ (`settings.py:26`, `WHITENOISE_USE_FINDERS = True`) |
| **PostgreSQL (Supabase)** | Production өгөгдлийн сан | `DATABASE_URL` байвал `dj-database-url`-аар холбогдоно. Supabase-ийн transaction pooler-т зориулж `prepare_threshold = None` тохируулсан. Локалд SQLite ашиглана |
| **Vercel** | Хостинг (serverless) | `vercel.json`-д `@vercel/python` нь `config/wsgi.py`-г ажиллуулна. Proxy-ийн ард HTTPS-ийг зөв танихын тулд `SECURE_PROXY_SSL_HEADER`, `CSRF_TRUSTED_ORIGINS = ["https://*.vercel.app"]` тохируулсан |
| **Google Gemini API** | AI | `gemini-3.5-flash-lite` загвар нь тэмдэглэлд богино дүгнэлт ба санал өгнө (`explore/ai.py`) |
| HTML + CSS + бага хэмжээний JS | Интерфейс | Framework-гүй CSS (flexbox, grid, `clamp()`), JS нь зөвхөн гар утасны цэс ба тестийн автомат илгээлтэд |

`config/settings.py:46-57` — DB сонголт:

```python
# DATABASE_URL (PostgreSQL) байвал тэрийг ашиглана, байхгүй бол local SQLite.
if os.environ.get("DATABASE_URL"):
    DATABASES = {"default": dj_database_url.config(
        conn_max_age=0,            # serverless (Vercel) дээр холболтыг удаан барихгүй
        ssl_require=True,
    )}
    DATABASES["default"]["DISABLE_SERVER_SIDE_CURSORS"] = True   # Neon/pgbouncer pooler-тэй зохицно
    # Supabase pooler (transaction mode)-д psycopg-ийн prepared statement-ийг унтраана.
    # ssl_require-ийн тавьсан sslmode-ыг устгахгүйн тулд OPTIONS-ыг дарж бичихгүй, нэмж оруулна.
    DATABASES["default"].setdefault("OPTIONS", {})["prepare_threshold"] = None
else:
    DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}}
```

`config/wsgi.py:19-21` — Vercel дээр асах бүрд migration-ийг автоматаар хийнэ:

```python
if os.environ.get("VERCEL"):
    from django.core.management import call_command
    call_command("migrate", interactive=False, verbosity=0)
```

### 6.3 Сан ба хувилбар

`requirements.txt`-д заасан хязгаар ба локал `.venv`-д суусан хувилбар (Python 3.14.2):

| Сан | `requirements.txt` | Суусан хувилбар | Зориулалт |
|---|---|---|---|
| Django | `>=5.2,<5.3` | 5.2.19 | Веб фреймворк |
| whitenoise | `>=6.7` | 6.12.0 | Static файл |
| dj-database-url | `>=2.2` | 3.1.2 | `DATABASE_URL`-ийг Django тохиргоо болгох |
| psycopg[binary] | `>=3.2` | 3.3.9 | PostgreSQL драйвер |
| google-genai | `>=3.9.0` | 3.9.0 | Gemini API-ийн албан ёсны Python SDK |

---

## 7. Хэрэгжүүлэлт

### 7.1 Models, migration, admin

**Models.** `explore/models.py`-д 4 загвар бий: `Entry`, `QuizResult`, `Reflection`, `AIUsage`. Хэрэглэгчид Django-гийн суурь `User` загварыг ашигласан. Бүх загвар `__str__` ба `Meta.ordering`-той.

`explore/models.py:5-17` — `Entry`:

```python
class Entry(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="entries", null=True, editable=False)
    mood = models.PositiveSmallIntegerField(choices=[(v,label) for v,label,_ in MOODS])
    day = models.DateField()
    note = models.CharField(max_length=800, blank=True)
    tags = models.JSONField(default=list, blank=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-day", "-pk"]

    def __str__(self):
        return f"{self.day:%Y-%m-%d} · {self.get_mood_display()} · {self.user}"
```

**Мөр мөрөөр:**

- `class Entry(models.Model)` — Django-гийн загвар. Migration хийхэд DB-д `explore_entry` хүснэгт үүснэ.
- `user = models.ForeignKey(...)` — тэмдэглэл бүр нэг хэрэглэгчид харьяалагдана (1:N). `on_delete=models.CASCADE` нь хэрэглэгч устахад түүний тэмдэглэлүүдийг хамт устгана. `related_name="entries"` нь `user.entries.all()` гэж хандах боломж өгнө. `null=True` нь Бие даалт №1-ийн хэрэглэгчгүй хуучин мөрүүдэд зориулагдсан. `editable=False` тул форм ба admin-ий формд энэ талбар гарахгүй, эзэмшигчийг гаднаас өөрчлөх боломжгүй.
- `mood = models.PositiveSmallIntegerField(choices=...)` — 1–5 хүртэлх мэдрэмж. Сонголтуудыг `data.MOODS`-аас үүсгэдэг тул template-д `entry.get_mood_display` нь «Таатай» гэх мэт нэрийг шууд буцаана.
- `day = models.DateField()` — тэмдэглэлийн өдөр. Хэрэглэгч өөрөө сонгоно (өнгөрсөн өдрийг нөхөж бичиж болно).
- `note = models.CharField(max_length=800, blank=True)` — 800 тэмдэгт хүртэлх чөлөөт бичвэр. `blank=True` тул хоосон үлдээж болно.
- `tags = models.JSONField(default=list, blank=True)` — шошгуудын жагсаалт. JSON тул нэмэлт хүснэгтгүйгээр олон шошго хадгална. `default=list` нь функц тул мөр бүр өөрийн шинэ хоосон жагсаалт авна.
- `created = models.DateTimeField(auto_now_add=True)` — мөр үүссэн хугацааг Django автоматаар бичнэ.
- `ordering = ["-day", "-pk"]` — шинэ өдрийнх эхэнд гарна. Нэг өдөр олон тэмдэглэл байвал хамгийн сүүлд нэмсэн нь эхэнд.
- `def __str__` — admin, shell, алдааны мэдээлэлд мөрийг «2026-12-11 · Таатай · demo» хэлбэрээр харуулна.

`explore/models.py:20-30` — `QuizResult`:

```python
class QuizResult(models.Model):
    # Нэвтэрсэн хэрэглэгчийн дуусгасан тест бүрийн үр дүн (зан төлөвийн 4 үсэгт код)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="results")
    code = models.CharField(max_length=4)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return f"{self.user} · {self.code} · {self.created:%Y-%m-%d %H:%M}"
```

**Мөр мөрөөр:**

- `user = models.ForeignKey(..., related_name="results")` — нэг хэрэглэгч тестийг олон удаа өгч болох тул 1:N. `user.results.all()` нь бүх үр дүнг буцаана.
- `code = models.CharField(max_length=4)` — «INFP» гэх мэт 4 үсэгт код. Тайлбар нь `data.TYPES`-д байгаа тул DB-д зөвхөн кодыг хадгална.
- `created` — тест дууссан хугацаа.
- `ordering = ["-created"]` — хамгийн сүүлийн үр дүн эхэнд гарна.
- `__str__` — «demo · INFP · 2026-12-11 10:30» хэлбэрээр харагдана.

`explore/models.py:33-44` — `Reflection` (1:1 холбоос):

```python
class Reflection(models.Model):
    # Нэг тэмдэглэлд харгалзах нэг эргэцүүлэл (1:1 холбоос)
    entry = models.OneToOneField(Entry, on_delete=models.CASCADE, related_name="reflection")
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return f"Эргэцүүлэл #{self.entry_id}"
```

**Мөр мөрөөр:**

- `entry = models.OneToOneField(Entry, ...)` — тэмдэглэл бүр хамгийн ихдээ нэг AI сэтгэгдэлтэй. DB-д `entry_id` багана `UNIQUE` болно. `related_name="reflection"` тул template-д `entry.reflection.text` гэж шууд хандана. Тэмдэглэл устахад сэтгэгдэл нь хамт устна (`CASCADE`).
- `text = models.TextField()` — AI-ийн хариу. Урт нь тодорхойгүй тул `CharField` биш `TextField`.
- `created = ...(auto_now_add=True)` — анх үүссэн хугацаа, дараа нь өөрчлөгдөхгүй.
- `updated = ...(auto_now=True)` — `save()` бүрд шинэчлэгдэнэ. Дахин AI санал хүсэхэд хэзээ шинэчилснийг харуулна.
- `ordering = ["-created"]` — admin-д шинэ сэтгэгдэл эхэнд гарна.
- `__str__` — харгалзах тэмдэглэлийн дугаараар «Эргэцүүлэл #9001» гэж харагдана.

`explore/models.py:47-58` — `AIUsage` (өдрийн AI хязгаарын тоолуур):

```python
class AIUsage(models.Model):
    # Хэрэглэгч өдөрт хэдэн удаа AI санал хүссэнийг тоолно (өдрийн хязгаарт)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="ai_usage")
    day = models.DateField()
    count = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["-day", "user"]
        constraints = [models.UniqueConstraint(fields=["user", "day"], name="unique_ai_usage_per_day")]

    def __str__(self):
        return f"{self.user} · {self.day} · {self.count}"
```

**Мөр мөрөөр:**

- `user = models.ForeignKey(...)` — тоолуурын эзэн (1:N, өдөр бүрт нэг мөр).
- `day = models.DateField()` — аль өдрийн тоолол болохыг заана. Маргааш нь шинэ мөр үүсэх тул тоо өөрөө 0-ээс эхэлнэ.
- `count = ...(default=0)` — тухайн өдөр API руу илгээсэн оролдлогын тоо.
- `ordering = ["-day", "user"]` — admin-д сүүлийн өдөр эхэнд, нэг өдрийнх нь хэрэглэгчээр эрэмбэлэгдэнэ.
- `UniqueConstraint(fields=["user", "day"])` — нэг хэрэглэгчид нэг өдөр хоёр тоолуур үүсэхийг DB-ийн түвшинд хориглоно.
- `__str__` — «demo · 2026-12-11 · 3» хэлбэрээр харагдана.

**Migration.** Загварын өөрчлөлт бүрийг `makemigrations` ажиллуулж үүсгэсэн 5 файлаар хянадаг:

| Файл | Агуулга |
|---|---|
| `0001_initial.py` | `Entry` хүснэгт |
| `0002_entry_user.py` | `Entry.user` FK нэмсэн (бүртгэлтэй болсны дараа) |
| `0003_quizresult_reflection.py` | `QuizResult`, `Reflection` хүснэгтүүд |
| `0004_aiusage.py` | `AIUsage` хүснэгт ба `unique_ai_usage_per_day` хязгаарлалт |
| `0005_meta_ordering.py` | `Reflection`, `AIUsage`-ийн `Meta.ordering` |

`explore/migrations/0003_quizresult_reflection.py:10-13` — хамаарал:

```python
    dependencies = [
        ('explore', '0002_entry_user'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]
```

**Мөр мөрөөр:**

- `dependencies = [` — энэ migration-ийг ажиллуулахаас өмнө заавал хийгдсэн байх migration-уудын жагсаалт.
- `('explore', '0002_entry_user'),` — `Entry.user` FK нэмэгдсэний дараа л шинэ хүснэгтүүд үүснэ. Ингэснээр migration-ууд дарааллаараа ажиллана.
- `migrations.swappable_dependency(settings.AUTH_USER_MODEL),` — `QuizResult.user` нь `User` хүснэгт рүү заадаг тул тэр хүснэгт эхэлж үүссэн байх ёстой. `AUTH_USER_MODEL`-ийг ашигласан тул хэрэглэгчийн загварыг сольсон ч ажиллана.

Demo өгөгдлийг `python manage.py loaddata demo` командаар ачаална (`explore/fixtures/demo.json`). Үүнд `demo` хэрэглэгч, 12 тэмдэглэл, 3 тестийн үр дүн, 3 AI сэтгэгдэл орсон. Хэрэглэгчийг natural key (`["demo"]`)-ээр холбож, бусад бичлэгт 9001-ээс эхэлсэн pk өгсөн. Ингэснээр бодит DB-ийн бичлэгүүд дарагдахгүй.

**Admin.** `explore/admin.py:5-10`:

```python
@admin.register(Entry)
class EntryAdmin(admin.ModelAdmin):
    # Тэмдэглэлийг өдөр, мэдрэмж, хэрэглэгчээр нь харах ба шүүх
    list_display = ("day", "user", "mood", "note", "created")
    list_filter = ("mood", "day")
    search_fields = ("note", "user__username")
```

**Мөр мөрөөр:**

- `@admin.register(Entry)` — `Entry` загварыг `/admin/` дээр доорх тохиргоотойгоор бүртгэнэ (`admin.site.register`-тэй ижил).
- `class EntryAdmin(admin.ModelAdmin)` — admin-ий жагсаалт ба формын тохиргоо.
- `list_display = (...)` — жагсаалтын хүснэгтэд харагдах баганууд: өдөр, хэрэглэгч, мэдрэмж, бичвэр, үүссэн хугацаа.
- `list_filter = ("mood", "day")` — баруун талд мэдрэмж ба огноогоор шүүх самбар гарна.
- `search_fields = ("note", "user__username")` — хайлтын талбар. `user__username` нь FK-ээр дамжиж хэрэглэгчийн нэрээр хайна.

`QuizResult` (`code`-оор шүүнэ), `Reflection` (`text`, `entry__note`-оор хайна) ба `AIUsage` (өдрөөр шүүж, хэрэглэгчийн нэрээр хайна) мөн адил бүртгэгдсэн (`admin.py:13-35`). Ингэснээр 4 загвар бүгд admin-д харагдана.

[SCREENSHOT: /admin/explore/entry/ — жагсаалт, баруун талын шүүлтүүр, хайлтын талбар]

### 7.2 URL routing

Үндсэн `config/urls.py` нь admin-ийг салгаж, үлдсэнийг app руу дамжуулна (`config/urls.py:3-8`):

```python
urlpatterns = [
    path("admin/", admin.site.urls),   # удирдлагын самбар
    path("", include("explore.urls")),
]
# DEBUG=False үед олдоогүй хуудсанд өөрийн 404 хуудсыг харуулна
handler404 = "explore.views.not_found"
```

**Мөр мөрөөр:**

- `path("admin/", admin.site.urls)` — Django-гийн admin самбарыг `/admin/` дээр холбоно.
- `path("", include("explore.urls"))` — бусад бүх замыг `explore` app-ийн `urls.py` руу дамжуулна. Ингэснээр app-ийн URL-ууд нэг газар төвлөрнө.
- `handler404 = "explore.views.not_found"` — `DEBUG=False` үед олдоогүй хуудсанд Django-гийн энгийн хуудасны оронд өөрийн цэстэй 404 хуудсыг харуулна.

`explore/urls.py:4-18` — `app_name`-ээр namespace үүсгэж, path converter ашигласан:

```python
app_name = "explore"
urlpatterns = [
    path("", views.home, name="home"),
    path("test/", views.quiz, name="quiz"),
    path("test/result/", views.result, name="result"),
    path("types/", views.types, name="types"),
    path("types/<str:code>/", views.type_detail, name="type_detail"),
    ...
    path("journal/<int:pk>/edit/", views.mood, name="edit"),
    path("journal/<int:pk>/delete/", views.delete, name="delete"),
    path("journal/<int:pk>/reflect/", views.reflect_view, name="reflect"),
```

**Мөр мөрөөр:**

- `app_name = "explore"` — namespace. Template-д `{% url 'explore:home' %}`, view-д `redirect("explore:journal")` гэж нэрээр нь хандана.
- `path("", views.home, name="home")` — нүүр хуудас. Бүх path `name=`-тэй тул URL-ийг кодонд хатуу бичих шаардлагагүй.
- `path("test/", ...)`, `path("test/result/", ...)` — тест ба үр дүн. Хариулт session-д хадгалагддаг тул URL-д параметр алга.
- `path("types/<str:code>/", ...)` — динамик route: `<str:code>` нь INFP гэх мэт кодыг `type_detail(request, code)` руу дамжуулна. Байхгүй код бол view 404 буцаана.
- `path("journal/<int:pk>/edit/", views.mood, ...)` — `<int:pk>` нь зөвхөн тоо хүлээж авна (`/journal/abc/edit/` бол шууд 404). Шинэ тэмдэглэлтэй нэг view-ийг хуваалцана.
- `path("journal/<int:pk>/delete/", ...)` — устгах баталгаажуулалт (GET) ба устгал (POST).
- `path("journal/<int:pk>/reflect/", ...)` — тэмдэглэл дээр AI санал авах (зөвхөн POST).

Нийт 15 URL-аас 4 нь динамик параметртэй (`<str:code>` 1, `<int:pk>` 3).

- `<int:pk>` нь зөвхөн тоо хүлээж авна, `<str:code>` нь INFP гэх мэт кодыг view руу дамжуулна.
- Шинэ тэмдэглэл (`/mood/`) ба засах (`/journal/<pk>/edit/`) нь нэг `views.mood`-ийг хуваалцдаг. `pk` байгаа эсэхээр аль горим болохыг ялгана.
- Template-д URL-ийг хатуу бичихгүй, `{% url 'explore:edit' entry.pk %}` гэж нэрээр нь үүсгэнэ. Template бүрээс `href="/…"` хэлбэрийн хатуу холбоос хайхад нэг ч олдоогүй.

### 7.3 Views

Бүх view функцэн хэлбэртэй. HTTP аргыг decorator-оор хязгаарласан: `@require_safe` (GET/HEAD), `@require_POST`, `@require_http_methods`. Хуудас бүрт цэс дамжуулах ажлыг `page()` helper гүйцэтгэнэ (`views.py:23-24`):

```python
def page(request, template, active, **context):
    return render(request, f"explore/{template}.html", {"active":active,"nav":NAV,**context})
```

**Мөр мөрөөр:**

- `def page(request, template, active, **context)` — template-ийн нэр, идэвхтэй цэсний нэр ба бусад хувьсагчдыг хүлээж авна.
- `return render(...)` — `explore/<template>.html`-ийг дүрсэлнэ. `active` ба `nav`-ыг үргэлж нэмдэг тул view бүр цэсээ дахин бичих шаардлагагүй. `**context` нь view-ийн өгсөн бусад утгыг нэгтгэнэ.

**CRUD.** Хэрэглэгч зөвхөн өөрийн тэмдэглэлд хандана (`views.py:114-115`):

```python
def own_entries(request):
    return Entry.objects.filter(user=request.user)
```

**Мөр мөрөөр:**

- `def own_entries(request)` — CRUD-ийн бүх view энэ функцээр дамжина.
- `return Entry.objects.filter(user=request.user)` — зөвхөн нэвтэрсэн хэрэглэгчийн тэмдэглэлүүдийг буцаана. `get_object_or_404`-тэй хамт ашиглахад бусдын тэмдэглэл «олдсонгүй» (404) болно.

| Үйлдэл | View | Гол мөр |
|---|---|---|
| Create | `mood` (pk байхгүй) | `form.save(commit=False)` → `saved.user=request.user` → `saved.save()` (`views.py:163-166`) |
| Read | `journal` | `own_entries(request).select_related("reflection")` (`views.py:175`) |
| Update | `mood` (pk-тай) | `EntryForm(..., instance=entry)` → `form.save()` (`views.py:160-166`) |
| Delete | `delete` | GET дээр баталгаажуулах хуудас, POST дээр `entry.delete()` (`views.py:207-215`) |

`get_object_or_404(own_entries(request),pk=pk)` (`views.py:156, 210, 221`) нь өөр хэрэглэгчийн тэмдэглэлд хандахад 404 буцаана. Тэр тэмдэглэл байгаа эсэх нь ч ил гарахгүй.

Үүсгэх ба засах нь нэг `mood` view-д `ModelForm`-оор хийгдэнэ (`views.py:153-170`):

```python
@login_required
@require_http_methods(["GET","HEAD","POST"])
def mood(request,pk=None):
    entry = get_object_or_404(own_entries(request),pk=pk) if pk else None
    today=localdate()
    # Засах үед instance-аас утгуудыг авна; шинэ тэмдэглэлд өнөөдрийн огноо ба нүүрээс сонгосон мэдрэмж
    initial = None if entry else {
        "day":today, "mood":request.GET.get("mood") if request.GET.get("mood") in {"1","2","3","4","5"} else None}
    form=EntryForm(request.POST if request.method=="POST" else None,instance=entry,initial=initial)
    if request.method=="POST" and form.is_valid():
        saved=form.save(commit=False)
        if not entry:
            saved.user=request.user   # эзэмшигчийг формоос биш, нэвтэрсэн хэрэглэгчээс онооно
        saved.save()
        messages.success(request,"Тэмдэглэл хадгалагдлаа.")
        return redirect("explore:journal")
```

**Мөр мөрөөр:**

- `@login_required` — нэвтрээгүй бол `/login/?next=/mood/` руу чиглүүлнэ.
- `@require_http_methods([...])` — GET, HEAD, POST-оос бусад аргад 405 буцаана.
- `def mood(request,pk=None)` — `/mood/` дээр `pk` байхгүй (шинэ), `/journal/<pk>/edit/` дээр `pk`-тай (засах).
- `entry = get_object_or_404(own_entries(request),pk=pk) if pk else None` — засах үед зөвхөн өөрийн тэмдэглэлийг олно, бусдынх бол 404.
- `initial = None if entry else {...}` — шинэ тэмдэглэлд өнөөдрийн огноог, нүүр хуудаснаас `?mood=4` гэж ирсэн бол тэр мэдрэмжийг урьдчилан сонгоно. Засах үед `instance`-аас утгууд автоматаар ирнэ.
- `form=EntryForm(..., instance=entry, initial=initial)` — POST үед илгээсэн өгөгдлөөр, GET үед хоосон форм үүсгэнэ. `instance` өгвөл `ModelForm` тэр мөрийг засна.
- `saved=form.save(commit=False)` — формын утгуудаар `Entry` объект бэлтгэнэ, гэхдээ DB-д хараахан бичихгүй.
- `if not entry: saved.user=request.user` — шинэ тэмдэглэлийн эзэмшигчийг нэвтэрсэн хэрэглэгчээр онооно. `user` нь формд байхгүй тул гаднаас өөрчлөх боломжгүй.
- `saved.save()` — шинэ бол `INSERT`, засах бол `UPDATE` хийнэ.
- `messages.success(...)` ба `redirect("explore:journal")` — амжилтын мессеж үлдээж, Post/Redirect/Get загвараар журнал руу буцаана.

**Хайлт.** `views.py:73-77`. 16 төрлийг код, нэр, тайлбараар том жижиг үсэг ялгахгүйгээр хайна:

```python
def types(request):
    q = request.GET.get("q","").strip()[:80]
    profiles = [t for t in TYPES.values() if q.casefold() in " ".join((t["code"],t["name"],t["summary"])).casefold()]
    return page(request,"types","types",profiles=profiles,q=q)
```

**Мөр мөрөөр:**

- `q = request.GET.get("q","").strip()[:80]` — хайлтын үгийг URL-аас авч, хоосон зайг арилгаад 80 тэмдэгтээр хязгаарлана.
- `profiles = [... if q.casefold() in " ".join(...).casefold()]` — код, нэр, товч тайлбарыг нэг мөр болгон нийлүүлж, том жижиг үсэг ялгахгүйгээр (`casefold`) хайна. `q` хоосон бол бүх 16 төрөл гарна.
- `return page(...,profiles=profiles,q=q)` — үр дүн ба хайсан үгийг template руу буцаана. Template нь `{{ profiles|length }}`-ээр олдсон тоог харуулна.

**Шүүлт.** `views.py:179-187`. Журналыг огнооны хязгаараар шүүх ба буруу огноог барих:

```python
    try:
        since=date.fromisoformat(start) if start else None
        until=date.fromisoformat(end) if end else None
        if since and until and since>until:
            raise ValueError
        if since: entries=entries.filter(day__gte=since)
        if until: entries=entries.filter(day__lte=until)
    except ValueError:
        error="Эхлэх огноо дуусах огнооноос хойш байж болохгүй. Огноогоо шалгаарай."
```

**Мөр мөрөөр:**

- `since=date.fromisoformat(start) if start else None` — `?start=2026-12-01`-ийг огноо болгоно. Буруу хэлбэртэй бол `ValueError` шидэгдэнэ.
- `until=...` — дуусах огноог мөн адил.
- `if since and until and since>until: raise ValueError` — эхлэх нь дуусахаас хойш байвал алдаа гэж үзнэ.
- `if since: entries=entries.filter(day__gte=since)` — `day >= since` нөхцөл нэмнэ.
- `if until: entries=entries.filter(day__lte=until)` — `day <= until` нөхцөл нэмнэ.
- `except ValueError: error=...` — апп унахгүй, шүүлтгүй жагсаалт ба ойлгомжтой алдааны мессеж харуулна.

Үүний дараа `Counter`-оор хамгийн олон давтагдсан мэдрэмж, дундаж, долоо хоногийн 7 нүдтэй тоймыг тооцно (`views.py:188-205`).

**Form.** `explore/forms.py:11-28`. `EntryForm` нь `Entry` загвараас үүсгэсэн `ModelForm` бөгөөд талбарыг шалгаж, ирээдүйн огноог хориглоно:

```python
class EntryForm(forms.ModelForm):
    # Entry загвараас талбаруудыг автоматаар үүсгэнэ; user-ийг view дотор онооно
    tags = forms.MultipleChoiceField(choices=[(t,t) for t in TAGS],required=False)

    class Meta:
        model = Entry
        fields = ["mood", "tags", "note", "day"]
        widgets = {
            "note": forms.Textarea(attrs={"rows":4,"placeholder":"Юу санаанд чинь үлдэв? Нэг өгүүлбэр ч байж болно."}),
            "day": forms.DateInput(format="%Y-%m-%d", attrs={"type":"date"}),
        }
        error_messages = {"mood": {"required": "Мэдрэмжээ сонгоорой."}}

    def clean_day(self):
        day = self.cleaned_data["day"]
        if day > localdate():
            raise forms.ValidationError("Ирээдүйн огноо сонгох боломжгүй.")
        return day
```

**Мөр мөрөөр:**

- `class EntryForm(forms.ModelForm)` — талбар, төрөл, хязгаарыг (`max_length=800`, `mood`-ийн 1–5 сонголт) `Entry` загвараас автоматаар авна. Загвар өөрчлөгдөхөд форм дагаж өөрчлөгдөнө.
- `tags = forms.MultipleChoiceField(...)` — загварт `JSONField` боловч формд зөвхөн `data.TAGS`-д байгаа шошгыг checkbox-оор сонгуулна. Жагсаалтаас гадуурх утгыг хүлээж авахгүй.
- `model = Entry` — аль загварт зориулсан болохыг заана.
- `fields = ["mood", "tags", "note", "day"]` — зөвхөн эдгээр 4 талбар формд орно. `user`, `created` орохгүй тул хэрэглэгч эзэмшигч эсвэл үүссэн хугацааг өөрчилж чадахгүй.
- `widgets = {...}` — `note`-д 4 мөр бүхий `Textarea`, `day`-д браузерын огноо сонгогч (`type="date"`).
- `error_messages = {...}` — мэдрэмж сонгоогүй бол монгол хэлээр алдаа харуулна.
- `def clean_day(self)` — `day` талбарын нэмэлт шалгалт.
- `if day > localdate(): raise forms.ValidationError(...)` — Улаанбаатарын цагаар өнөөдрөөс хойшхи огноог хориглоно.
- `return day` — шалгалт давсан утгыг буцаана.

**Auth.** Django-гийн `User`, `authenticate`, `login`, `logout`-ыг ашигласан. Нэвтрэх нэр нь имэйл эсвэл утасны дугаар бөгөөд `normalize_identifier` үүнийг нэг хэлбэрт оруулна (`forms.py:45-51`):

```python
    compact = re.sub(r"[\s\-().]", "", value)
    if re.fullmatch(r"\d{8}", compact):                  # 99112233
        return "+976" + compact, "phone"
    if re.fullmatch(r"976\d{8}", compact):               # 97699112233
        return "+" + compact, "phone"
    if re.fullmatch(r"\+\d{9,15}", compact):             # +97699112233, +821012345678
        return compact, "phone"
```

**Мөр мөрөөр:**

- `compact = re.sub(r"[\s\-().]", "", value)` — хоосон зай, зураас, хаалт, цэгийг арилгана. «99 11-22-33» нь «99112233» болно.
- `if re.fullmatch(r"\d{8}", compact): return "+976" + compact, "phone"` — 8 оронтой монгол дугаарт улсын кодыг нэмнэ.
- `if re.fullmatch(r"976\d{8}", compact): return "+" + compact, "phone"` — «976…» гэж эхэлсэн бол урд нь «+» нэмнэ.
- `if re.fullmatch(r"\+\d{9,15}", compact): return compact, "phone"` — олон улсын хэлбэрийн дугаарыг хэвээр нь авна.
- Ингэснээр нэг дугаарыг ямар ч хэлбэрээр бичсэн ч нэг `username` болж, давхар бүртгэл үүсэхгүй.

`SignupForm` нь нууц үг таарч байгааг шалгаад `validate_password`-оор хүчийг нь шалгана (`forms.py:66-77`). `LoginForm` нь `authenticate()`-ийг дуудна (`forms.py:101`). Нэвтрэх шаардлагатай view-үүд `@login_required` decorator-той. Нэвтэрсний дараа анх хүссэн хуудас руу буцаахдаа `safe_next()`-ээр зөвхөн өөрийн домэйны холбоосыг зөвшөөрнө (`views.py:117-120`):

```python
def safe_next(request):
    target = request.POST.get("next") or request.GET.get("next") or ""
    ok = url_has_allowed_host_and_scheme(target, allowed_hosts={request.get_host()}, require_https=request.is_secure())
    return target if ok else ""
```

**Мөр мөрөөр:**

- `target = request.POST.get("next") or request.GET.get("next") or ""` — формын нуугдмал талбар эсвэл URL-аас `next`-ийг авна.
- `ok = url_has_allowed_host_and_scheme(...)` — холбоос нь харьцангуй (`/journal/`) эсвэл яг энэ сайтын домэйнтэй эсэхийг шалгана. HTTPS хүсэлт дээр HTTP холбоосыг зөвшөөрөхгүй.
- `return target if ok else ""` — аюулгүй бол буцаана, үгүй бол хоосон мөр буцааж view нь `/journal/` руу чиглүүлнэ. `https://evil.example/` гэх мэт гадаад холбоос (open redirect) ажиллахгүй.

Тестийн хариултуудыг DB-д биш, session-д хадгалдаг. Нэвтэрсэн хэрэглэгчийн үр дүнг зөвхөн сүүлийн хариултын POST дээр хадгалдаг тул үр дүнгийн хуудсыг refresh хийхэд давхардахгүй (`views.py:50-56`):

```python
            if step == len(QUESTIONS):
                # Үр дүнг зөвхөн энд (сүүлийн хариултын POST) хадгална — result хуудсыг refresh хийхэд давхардахгүй
                keys = [str(i) for i in range(1, len(QUESTIONS)+1)]
                if request.user.is_authenticated and all(k in answers for k in keys):
                    code, _ = score([answers[k] for k in keys])
                    QuizResult.objects.create(user=request.user, code=code)
                return redirect("explore:result")
```

**Мөр мөрөөр:**

- `if step == len(QUESTIONS):` — сүүлийн (20 дахь) асуултад хариулсан үед л ажиллана.
- `keys = [str(i) for i in range(1, len(QUESTIONS)+1)]` — session-д хадгалагдах хариултын түлхүүрүүд («1» … «20»).
- `if request.user.is_authenticated and all(k in answers for k in keys):` — нэвтэрсэн бөгөөд бүх асуултад хариулсан бол л хадгална.
- `code, _ = score([...])` — хариултуудаас 4 үсэгт кодыг тооцно.
- `QuizResult.objects.create(user=request.user, code=code)` — DB-д нэг мөр нэмнэ.
- `return redirect("explore:result")` — үр дүнгийн хуудас (GET) руу чиглүүлнэ. Тэр хуудас юу ч хадгалдаггүй тул refresh хийхэд давхардахгүй.

[SCREENSHOT: /journal/ — огнооны шүүлтүүр, статистикийн 3 нүд, долоо хоногийн тойм, тэмдэглэлийн жагсаалт]
[SCREENSHOT: /types/?q=infp — хайлтын үр дүн]
[SCREENSHOT: /signup/ — буруу утасны дугаар эсвэл сул нууц үг оруулахад гарах алдааны мессеж]

### 7.4 Templates

**base ба extends.** `base.html` нь бүх хуудасны нийтлэг бүтэц: `<head>`, дээд цэс, flash мессеж, footer. Хуудас бүр `title` ба `content` block-ийг дарж бичнэ (`explore/templates/explore/base.html:1-7, 15-18`):

```django
{% load static %}<!doctype html>
<html lang="mn">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{% block title %}Өөрийгөө таних{% endblock %} · InnerMe</title>
<link rel="icon" type="image/svg+xml" href="{% static 'explore/art/83a46.svg' %}">
<link rel="stylesheet" href="{% static 'explore/style.css' %}">
<script defer src="{% static 'explore/ui.js' %}"></script></head>
...
<main class="wrap flow" id="main">
{% if messages %}<div class="notice mint" role="status">{% for message in messages %}<p>{{ message }}</p>{% endfor %}</div>{% endif %}
{% block content %}{% endblock %}
</main>
```

**Мөр мөрөөр:**

- `{% load static %}<!doctype html>` — `{% static %}` tag-ийг идэвхжүүлж, HTML5 баримт эхэлнэ.
- `<html lang="mn">` — хуудасны хэл монгол гэдгийг дэлгэц уншигч ба хайлтын системд мэдэгдэнэ.
- `<meta charset="utf-8"><meta name="viewport" ...>` — кирилл үсэг зөв харагдах ба гар утсан дээр дэлгэцийн өргөнөөр харуулах (responsive-ийн суурь).
- `<title>{% block title %}Өөрийгөө таних{% endblock %} · InnerMe</title>` — хуудас бүр `title` block-ийг дарж бичнэ. Дарж бичээгүй бол «Өөрийгөө таних» гарна.
- `<link rel="icon" ...>`, `<link rel="stylesheet" ...>` — favicon ба CSS-ийг `{% static %}`-аар холбоно. Production-д WhiteNoise үйлчилнэ.
- `<script defer src="...ui.js">` — `defer` тул HTML бүрэн уншигдсаны дараа JS ажиллана.
- `<main class="wrap flow" id="main">` — гол агуулга. `id="main"` нь «Агуулга руу алгасах» холбоосын зорилго.
- `{% if messages %}...{% endif %}` — `messages.success/error`-оор үлдээсэн мэдэгдлүүдийг бүх хуудсанд нэг газар харуулна. `role="status"` нь дэлгэц уншигчид мэдэгдэнэ.
- `{% block content %}{% endblock %}` — хуудас бүрийн өөрийн агуулга энд орно.

`explore/templates/explore/404.html:1`:

```django
{% extends 'explore/base.html' %}{% block title %}Хуудас олдсонгүй{% endblock %}
```

**Мөр мөрөөр:**

- `{% extends 'explore/base.html' %}` — `base.html`-ийн бүх бүтцийг (цэс, footer, CSS) өвлөнө. Template-ийн хамгийн эхний tag байх ёстой.
- `{% block title %}Хуудас олдсонгүй{% endblock %}` — browser-ийн tab дээр «Хуудас олдсонгүй · InnerMe» гарна. Үлдсэн мөрөнд `content` block-ийг дарж бичнэ. 13 хуудас бүгд энэ загвараар бичигдсэн.

**Цэс.** `base.html:13`-т `nav` жагсаалтаар давталт хийж, `add` filter-ээр URL-ийн нэрийг угсарна. Идэвхтэй хуудсыг `aria-current`-ээр тэмдэглэнэ (мөрийн эхний хэсэг):

```django
<nav id="primary-nav" aria-label="Үндсэн цэс">{% for route,label in nav %}{% with target='explore:'|add:route %}<a href="{% url target %}" {% if active == route %}aria-current="page"{% endif %}>{{ label }}</a>{% endwith %}{% endfor %}
```

**Мөр мөрөөр (хэсэг хэсгээр):**

- `<nav id="primary-nav" aria-label="Үндсэн цэс">` — гар утасны «Цэс» товч `aria-controls`-оор энэ `id`-г заана.
- `{% for route,label in nav %}` — view-ийн `NAV` tuple-ээр (`("home","Нүүр")`, …) давтана.
- `{% with target='explore:'|add:route %}` — `add` filter-ээр «explore:home» гэх мэт URL-ийн нэрийг угсарна.
- `<a href="{% url target %}">` — нэрээр нь URL үүсгэнэ, хатуу бичсэн зам байхгүй.
- `{% if active == route %}aria-current="page"{% endif %}` — одоогийн хуудсыг тэмдэглэнэ. CSS үүгээр нь доогуур зураас тавина.

**include.** Зан төлөвийн карт нь `type_card.html` гэсэн дахин ашиглагдах хэсэг бөгөөд 3 хуудсанд оруулагдсан (`home.html:24`, `types.html:5`, `detail.html:7`):

```django
<div class="grid four">{% for profile in profiles %}{% include 'explore/type_card.html' %}{% empty %}
```

**Мөр мөрөөр:**

- `<div class="grid four">` — 4 баганатай CSS grid (§7.5).
- `{% for profile in profiles %}` — хайлтын үр дүнгийн төрөл бүрээр давтана.
- `{% include 'explore/type_card.html' %}` — картын HTML-ийг нэг файлаас оруулна. `profile` хувьсагчийг автоматаар хүлээж авна. Картыг өөрчлөхөд 3 хуудас зэрэг шинэчлэгдэнэ.
- `{% empty %}` — үр дүн хоосон бол «Тохирох төрөл олдсонгүй» гэж харуулна.

**static.** Хуудас бүрийн эхэнд `{% load static %}`-ийг дуудна. Зургийн замыг тогтмол бичиж (`{% static 'explore/art/2cd1a.svg' %}`) эсвэл хувьсагчаар өгч болно (`type_card.html:2`):

```django
<div class="type-art {{ profile.tone }}"><div class="medallion"><img src="{% static profile.medallion %}" alt=""><img src="{% static profile.art %}" alt=""></div>
```

**Мөр мөрөөр:**

- `class="type-art {{ profile.tone }}"` — төрөл бүрийн өнгөний class-ийг (`lavender`, `mint` гэх мэт) `data.TYPES`-аас авна.
- `{% static profile.medallion %}`, `{% static profile.art %}` — зургийн замыг хувьсагчаар дамжуулна. `{% static %}` нь `STATIC_URL`-ийг (`/static/`) урд нь залгана.
- `alt=""` — чимэглэлийн зураг тул дэлгэц уншигч алгасна.

**filter.** `journal.html:10-12`:

```django
<div class="between"><h3>{{ entry.get_mood_display }}</h3><time datetime="{{ entry.day|date:'Y-m-d' }}">{{ entry.day|date:"Y.m.d" }}</time></div>
{% if entry.note %}<p class="note">{{ entry.note }}</p>{% endif %}{% if entry.tags %}<p class="small">{{ entry.tags|join:" · " }}</p>{% endif %}
{% if entry.reflection %}<div class="card mint"><p class="eyebrow">AI санал</p><p>{{ entry.reflection.text|linebreaksbr }}</p></div>{% endif %}
```

**Мөр мөрөөр:**

- `{{ entry.get_mood_display }}` — `choices`-оос мэдрэмжийн нэрийг харуулна.
- `{{ entry.day|date:'Y-m-d' }}` — `<time datetime>`-д машинд уншигдах ISO огноо.
- `{{ entry.day|date:"Y.m.d" }}` — хэрэглэгчид «2026.12.11» хэлбэрээр.
- `{{ entry.tags|join:" · " }}` — шошгын жагсаалтыг нэг мөр болгоно.
- `{% if entry.reflection %}` — AI сэтгэгдэл байгаа үед л картыг харуулна. `select_related` тул нэмэлт query гарахгүй.
- `{{ entry.reflection.text|linebreaksbr }}` — AI-ийн хариуны мөр шилжилтийг `<br>` болгоно. Текст өөрөө escape хийгдсэн хэвээр.

`delete.html:2` — устгахын өмнө тэмдэглэлийн эхний хэсгийг харуулна:

```django
<p>{{ entry.day|date:"Y.m.d" }} · {{ entry.get_mood_display }}</p>{% if entry.note %}<p class="note">{{ entry.note|truncatewords:15 }}</p>{% endif %}
```

**Мөр мөрөөр:**

- `{{ entry.day|date:"Y.m.d" }}` — аль өдрийн тэмдэглэл болохыг харуулна.
- `{% if entry.note %}` — бичвэргүй тэмдэглэлд хоосон мөр гаргахгүй.
- `{{ entry.note|truncatewords:15 }}` — урт бичвэрийн эхний 15 үгийг харуулж, үлдсэнийг «…»-ээр товчилно. Хэрэглэгч аль тэмдэглэлийг устгах гэж байгаагаа таньж мэднэ.

| Filter | Хэрэглээ |
|---|---|
| `date` | Огноог `2026.12.11` хэлбэрээр харуулах (`journal.html`, `mood.html`, `delete.html`) |
| `truncatewords` | Устгах хуудсанд тэмдэглэлийн эхний 15 үгийг харуулах (`delete.html:2`) |
| `default` | Формын утга `None` үед хоосон мөр харуулах (`login.html:8`, `signup.html:7`) |
| `join` | Шошгын жагсаалтыг « · »-ээр холбох |
| `linebreaksbr` | AI-ийн хариуны мөр шилжилтийг хадгалах (HTML escape хэвээр) |
| `add` | Цэсний URL нэрийг угсрах |
| `stringformat` | Сонгосон мэдрэмжийг radio товчтой харьцуулах (`mood.html:6`) |
| `length` | Хайлтын үр дүнгийн тоо (`types.html:4`) |

Бүх POST форм `{% csrf_token %}`-той (жишээ нь `mood.html:5`). Хувьсагчийг Django автоматаар escape хийдэг тул хэрэглэгчийн бичсэн тэмдэглэл болон AI-ийн хариу HTML болж ажиллахгүй.

[SCREENSHOT: Нүүр хуудас — дээд цэс, hero хэсэг, type_card-ууд]

### 7.5 Responsive дизайн

CSS-ийг framework-гүй, нэг файлд (`explore/static/explore/style.css`, 145 мөр) бичсэн. `<meta name="viewport" content="width=device-width, initial-scale=1">` (`base.html:3`) нь responsive дизайн ажиллах суурь нөхцөл.

**Flexbox.** Мөр хэлбэрийн элементүүдэд ашигласан. `flex-wrap` нь багтахгүй бол дараагийн мөрөнд оруулна (`style.css:16, 19, 55-56`):

```css
.top-inner,.brand,nav,.actions,.between{display:flex;align-items:center;gap:12px}
nav{gap:24px;flex-wrap:wrap;font-size:.9rem}
.actions{flex-wrap:wrap;margin-block:14px}
.between{justify-content:space-between;flex-wrap:wrap}
```

**Мөр мөрөөр:**

- `.top-inner,.brand,nav,.actions,.between{display:flex;align-items:center;gap:12px}` — дээд мөр, лого, цэс, товчны эгнээг хэвтээ байрлуулж, босоо тэнхлэгээр голлуулна. `gap` нь элементийн хооронд 12px зай.
- `nav{gap:24px;flex-wrap:wrap;font-size:.9rem}` — цэсний холбоосын зай томруулж, багтахгүй бол дараагийн мөр рүү шилжүүлнэ.
- `.actions{flex-wrap:wrap;margin-block:14px}` — товчнууд нарийн дэлгэц дээр доошоо орно.
- `.between{justify-content:space-between;flex-wrap:wrap}` — гарчиг ба огноог хоёр захад байрлуулна, багтахгүй бол дараалуулна.

**Grid.** Картын торууд ба 2 баганатай layout-д ашигласан (`style.css:27, 41`):

```css
.split{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);align-items:center;gap:clamp(18px,3vw,42px)}
.grid{display:grid;gap:20px}.three{grid-template-columns:repeat(3,minmax(0,1fr))}.four{grid-template-columns:repeat(4,minmax(0,1fr))}.two{grid-template-columns:repeat(2,minmax(0,1fr))}
```

**Мөр мөрөөр:**

- `.split{...grid-template-columns:minmax(0,1.55fr) minmax(0,1fr)...}` — зүүн багана баруунаасаа 1.55 дахин өргөн. `minmax(0, …)` нь урт үгтэй үед багана хэтрэхээс сэргийлнэ. `gap:clamp(18px,3vw,42px)` нь дэлгэцийн өргөнөөс хамаарч 18–42px зай.
- `.grid{display:grid;gap:20px}` — бүх картын торны суурь.
- `.three`, `.four`, `.two` — 3, 4, 2 тэнцүү баганатай тор. `@media` дотор эдгээрийн баганы тоог багасгана.

Зарим тор `@media`-гүйгээр өөрөө зохицдог (`style.css:130, 136`):

```css
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}
.sign-strip{display:grid;grid-template-columns:repeat(auto-fill,minmax(98px,1fr));gap:8px}
```

**Мөр мөрөөр:**

- `.facts{...repeat(auto-fit,minmax(150px,1fr))...}` — багана бүр дор хаяж 150px. Хэдэн багана багтахыг браузер өөрөө тооцож, багтахгүй бол дараагийн мөр рүү шилжүүлнэ.
- `.sign-strip{...repeat(auto-fill,minmax(98px,1fr))...}` — 12 ордын товч 98px-ээс жижгэрэхгүй. `auto-fill` нь хоосон багана үлдээж болох тул сүүлийн мөрийн товчнууд хэт өргөсөхгүй.

Журналын долоо хоногийн тойм нь 7 тэнцүү баганатай (`style.css:92`):

```css
.week{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:8px;margin-block:14px}
```

**Мөр мөрөөр:**

- `repeat(7,minmax(0,1fr))` — 7 өдөр үргэлж нэг мөрөнд, тэнцүү өргөнтэй. `minmax(0,…)` тул 390px дэлгэцэнд ч хэтрэхгүй.
- `gap:8px;margin-block:14px` — нүдний хоорондын зай ба дээд, доод зай. 720px-ээс бага үед `gap:4px` болно.

**`clamp()`-ээр уян хэмжээ.** Гарчиг дэлгэцийн өргөнөөс хамааран жигд томорч, жижгэрнэ (`style.css:9`):

```css
h1{font-size:clamp(2rem,4.4vw,3.8rem);letter-spacing:-.035em}
```

**Мөр мөрөөр:**

- `clamp(2rem,4.4vw,3.8rem)` — гарчгийн хэмжээ дэлгэцийн өргөний 4.4%. Гэхдээ 2rem-ээс жижиг, 3.8rem-ээс том болохгүй. Ингэснээр breakpoint-гүйгээр жигд томорно.
- `letter-spacing:-.035em` — том гарчгийн үсгийн хоорондын зайг бага зэрэг багасгана.

**@media.** 3 breakpoint ба хөдөлгөөн багасгах тохиргоо (`style.css:101-104`, урт мөрүүдээс зарим дүрмийг сонгон харуулав):

```css
@media(max-width:950px){ … .four{grid-template-columns:repeat(2,minmax(0,1fr))}.mood-layout{grid-template-columns:1fr} … }
@media(max-width:720px){ … .js .menu{display:inline-flex}.js .top-inner>nav:not(.open){display:none}.split,.sidebar-grid,.footer-grid,.mood-layout>aside{grid-template-columns:1fr}.three,.two{grid-template-columns:1fr} … .mood-grid{grid-template-columns:repeat(3,minmax(0,1fr))} … }
@media(max-width:360px){.four{grid-template-columns:1fr}.button{padding-inline:12px}.field-row label{min-width:0;flex:1 1 115px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
```

**Мөр мөрөөр:**

- `@media(max-width:950px)` — tablet: 4 баганатай тор 2 багана, мэдрэмжийн хуудас 1 багана болно.
- `@media(max-width:720px)` — гар утас: `.js .menu{display:inline-flex}` нь «Цэс» товчийг гаргаж, `.js .top-inner>nav:not(.open){display:none}` нь хаалттай цэсийг нууна. `split`, `three`, `two` 1 багана, мэдрэмжийн 5 сонголт 3 баганад.
- `@media(max-width:360px)` — маш жижиг дэлгэц: `four` ч 1 багана, товчны дотор зай багасна, огнооны талбарууд шахагдана.
- `@media(prefers-reduced-motion:reduce)` — хөдөлгөөн багасгахыг хүссэн хэрэглэгчид зөөлөн гүйлгэлтийг унтраана.

| Өргөн | Өөрчлөлт |
|---|---|
| > 950px | 4 баганатай картын тор, 2 баганатай layout |
| ≤ 950px | 4 багана → 2 багана, мэдрэмжийн хуудас 1 багана |
| ≤ 720px | Цэс «Цэс» товчны ард нуугдана, `split`, `three`, `two` 1 багана, мэдрэмжийн 5 сонголт 3 баганад |
| ≤ 360px | Бүх тор 1 багана |

**Гар утасны цэс.** `.js` class-ыг JavaScript ачаалагдсан үед л нэмдэг. Тиймээс JS ажиллахгүй үед цэс нуугдахгүй (`ui.js:1-9`):

```js
// The menu remains visible when JavaScript is unavailable.
document.documentElement.classList.add("js");
const menu = document.querySelector(".menu");
const navigation = document.querySelector("#primary-nav");
function setMenu(open) {
  menu.setAttribute("aria-expanded", String(open));
  navigation.classList.toggle("open", open);
}
menu.addEventListener("click", () => setMenu(menu.getAttribute("aria-expanded") !== "true"));
```

**Мөр мөрөөр:**

- `document.documentElement.classList.add("js");` — `<html>`-д `js` class нэмнэ. CSS нь зөвхөн `.js` үед цэсийг нуудаг тул JS ачаалагдаагүй бол цэс үргэлж харагдана.
- `const menu = ...(".menu")`, `const navigation = ...("#primary-nav")` — «Цэс» товч ба цэсийг олно.
- `function setMenu(open)` — цэсийг нээх, хаах нэг функц.
- `menu.setAttribute("aria-expanded", String(open));` — дэлгэц уншигчид цэс нээлттэй эсэхийг мэдэгдэнэ.
- `navigation.classList.toggle("open", open);` — `open` class нь CSS-ийн `nav:not(.open)` дүрмийг цуцалж цэсийг харуулна.
- `menu.addEventListener("click", ...)` — товч дарах бүрд одоогийн төлөвийн эсрэгээр солино. (`ui.js:10-15` нь Esc товчоор цэсийг хааж, focus-ийг товч руу буцаана.)

[SCREENSHOT: Нүүр хуудас — desktop (1280px) ба гар утас (375px) зэрэгцүүлсэн]
[SCREENSHOT: Гар утсан дээр «Цэс» товч дарж нээсэн цэс]
[SCREENSHOT: /mood/ — гар утсан дээрх 3 баганатай мэдрэмжийн сонголт]

### 7.6 AI модуль

**Сонгосон шалтгаан.** Хэрэглэгч тэмдэглэлээ бичсэний дараа түүнийг сонсож, ойлгосныг илэрхийлэх богино хариу өгөх нь InnerMe-ийн «өөрийгөө сонсох» зорилготой нийцдэг. Google-ийн Gemini API-ийн `gemini-3.5-flash-lite` загварыг дараах шалтгаанаар сонгосон:

- Даалгавар нь 2–3 өгүүлбэрийн богино хариу тул хамгийн хурдан Flash-Lite загвар хангалттай. Энэ загвар Gemini API-ийн үнэгүй түвшинд (Free Tier) input ба output нь «Free of charge» байдаг тул оюутны демод зардалгүй.
- System instruction-оор өнгө аяс ба хязгаарыг (онош тавихгүй, эмнэлгийн зөвлөгөө өгөхгүй) тодорхой зааж өгөх боломжтой.
- Албан ёсны Python SDK (`google-genai`) нь timeout, retry, HTTP статус кодтой алдааг бэлэн өгдөг.

**Нууцлалын анхааруулга.** Gemini API-ийн нөхцлийн дагуу үнэгүй түвшинд (Unpaid Services) илгээсэн өгөгдөл ба хариуг Google өөрийн бүтээгдэхүүнийг сайжруулахад ашиглаж, хүн уншиж шалгаж болзошгүй тул энэ тохиргоо нь хувийн тэмдэглэлд тохиромжгүй бөгөөд зөвхөн демо зориулалттай.

**Ажиллах урсгал.**

```mermaid
sequenceDiagram
    actor U as Хэрэглэгч
    participant V as views.reflect_view
    participant A as ai.reflect
    participant G as Gemini API
    participant DB as Reflection
    U->>V: POST /journal/<pk>/reflect/ (csrf)
    V->>V: own_entries → өөрийнх биш бол 404
    V->>V: note ба tags хоосон бол алдааны мессеж
    V->>V: AIUsage: өнөөдөр 10 удаа хүссэн бол хязгаарын мессеж
    V->>A: reflect(entry)
    A->>A: GEMINI_API_KEY байхгүй бол AIUnavailable
    A->>G: interactions.create (timeout 15с, 2 оролдлого)
    G-->>A: хариу
    A-->>V: текст (эсвэл AIRateLimited / AIUnavailable)
    V->>DB: update_or_create(entry, text)
    V-->>U: redirect /journal/ (AI санал харагдана)
```

**Мөр мөрөөр:**

- `U->>V: POST /journal/<pk>/reflect/` — хэрэглэгч журнал дээрх «AI санал» товчийг дарна (CSRF токентой форм).
- `own_entries → өөрийнх биш бол 404` — тэмдэглэл нэвтэрсэн хэрэглэгчийнх эсэхийг шалгана.
- `note ба tags хоосон бол алдааны мессеж` — илгээх агуулгагүй бол энд зогсоно.
- `AIUsage: өнөөдөр 10 удаа хүссэн бол хязгаарын мессеж` — өдрийн хязгаарыг шалгаад тоог 1-ээр нэмнэ.
- `V->>A: reflect(entry)` — `ai.py` руу тэмдэглэлийг дамжуулна.
- `GEMINI_API_KEY байхгүй бол AIUnavailable` — түлхүүргүй үед API дуудахгүй.
- `A->>G: interactions.create` — Gemini руу 15 секундийн timeout, 2 оролдлоготой хүсэлт илгээнэ.
- `A-->>V: текст (эсвэл AIRateLimited / AIUnavailable)` — амжилттай бол текст, үгүй бол алдааны төрлийг буцаана.
- `V->>DB: update_or_create(entry, text)` — сэтгэгдлийг хадгална эсвэл шинэчилнэ.
- `V-->>U: redirect /journal/` — журнал руу буцаж, сэтгэгдэл тэмдэглэлийн доор харагдана.

`explore/views.py:217-240`:

```python
@login_required
@require_POST
def reflect_view(request,pk):
    # Зөвхөн өөрийн тэмдэглэлд AI санал авна; бусдынх 404
    entry=get_object_or_404(own_entries(request),pk=pk)
    if not entry.note and not entry.tags:
        messages.error(request,"AI санал авахын тулд тэмдэглэлдээ бичвэр эсвэл шошго нэмээрэй.")
        return redirect("explore:journal")
    # Өдрийн хязгаар: API руу илгээсэн оролдлого бүрийг (амжилтгүй нь ч) тоолно
    usage,_=AIUsage.objects.get_or_create(user=request.user,day=localdate())
    if usage.count>=AI_DAILY_LIMIT:
        messages.error(request,f"Өнөөдрийн AI саналын хязгаар ({AI_DAILY_LIMIT}) дууслаа. Маргааш дахин оролдоно уу.")
        return redirect("explore:journal")
    AIUsage.objects.filter(pk=usage.pk).update(count=F("count")+1)
    try:
        text=reflect(entry)
    except AIRateLimited:
        messages.error(request,"Түр хугацаанд хэт олон хүсэлт гарлаа, дараа дахин оролдоно уу.")
        return redirect("explore:journal")
    except AIUnavailable:
        messages.error(request,"AI одоогоор хариулсангүй, дараа дахин оролдоно уу.")
        return redirect("explore:journal")
    Reflection.objects.update_or_create(entry=entry,defaults={"text":text})
    return redirect("explore:journal")
```

**Мөр мөрөөр:**

- `@login_required`, `@require_POST` — нэвтэрсэн хэрэглэгч зөвхөн CSRF токентой POST-оор дуудна. GET-ээр (жишээ нь холбоос дарж) AI дуудагдахгүй.
- `entry=get_object_or_404(own_entries(request),pk=pk)` — зөвхөн өөрийн тэмдэглэл, бусдынх 404.
- `if not entry.note and not entry.tags:` — AI-д илгээх агуулгагүй бол API дуудахгүй, мессеж харуулна.
- `usage,_=AIUsage.objects.get_or_create(user=request.user,day=localdate())` — өнөөдрийн тоолуурыг авна, байхгүй бол 0-ээр үүсгэнэ.
- `if usage.count>=AI_DAILY_LIMIT:` — өнөөдөр 10 удаа хүссэн бол хязгаарын мессеж харуулж API дуудахгүй.
- `AIUsage.objects.filter(pk=usage.pk).update(count=F("count")+1)` — тоог DB дотор нэмнэ (`F()`). Хоёр хүсэлт зэрэг ирсэн ч тоо алдагдахгүй. API дуудахаас өмнө тоолдог тул амжилтгүй оролдлого ч тоологдоно.
- `text=reflect(entry)` — `ai.py` руу илгээж хариуг авна.
- `except AIRateLimited:` — Gemini-ийн quota (429) дууссан бол тусгай мессеж.
- `except AIUnavailable:` — түлхүүргүй, сүлжээний алдаа, хоосон хариу гэх мэт бусад бүх тохиолдол. Апп унахгүй, юу ч хадгалагдахгүй.
- `Reflection.objects.update_or_create(entry=entry,defaults={"text":text})` — сэтгэгдэл байхгүй бол үүсгэнэ, байвал текстийг нь шинэчилнэ (OneToOne тул давхардахгүй).
- `return redirect("explore:journal")` — журнал руу буцаж, шинэ AI сэтгэгдэл тэмдэглэлийн доор харагдана.

**Өдрийн хязгаар.** Хэрэглэгч бүр өдөрт хамгийн ихдээ 10 удаа AI санал хүснэ (`AI_DAILY_LIMIT = 10`). Тоолуурыг `AIUsage` загварт (хэрэглэгч, өдөр, тоо; `user`+`day` давтагдашгүй) хадгалдаг (`explore/models.py:47-58`, migration `0004_aiusage`). API руу илгээсэн оролдлого бүр, амжилтгүй нь ч тоологдоно. Ингэснээр нэг хэрэглэгч үнэгүй түвшний quota-г дангаараа дуусгахаас сэргийлнэ.

**Prompt.** System instruction (`explore/ai.py:15-19`):

```python
SYSTEM_PROMPT = (
    "Чи InnerMe аппын зөөлөн, дэмжлэгтэй туслах. Хэрэглэгчийн тэмдэглэлийг уншиж, "
    "мэдрэмжийг нь 2-3 өгүүлбэрээр тусгаад нэг жижиг санал өг. Онош бүү тавь, "
    "эмнэлгийн зөвлөгөө бүү өг. Монголоор хариул."
)
```

**Мөр мөрөөр:**

- «Чи InnerMe аппын зөөлөн, дэмжлэгтэй туслах.» — загварт дүр ба өнгө аясыг онооно.
- «Хэрэглэгчийн тэмдэглэлийг уншиж, мэдрэмжийг нь 2-3 өгүүлбэрээр тусгаад нэг жижиг санал өг.» — хариуны бүтэц ба уртыг заана (300 токенд багтана).
- «Онош бүү тавь, эмнэлгийн зөвлөгөө бүү өг.» — сэтгэл зүйн онош эсвэл эмчилгээний зөвлөгөө өгөхөөс сэргийлнэ.
- «Монголоор хариул.» — хэрэглэгч ямар хэлээр бичсэнээс үл хамааран монголоор хариулна.

Хэрэглэгчийн мессежид зөвхөн тухайн тэмдэглэлийн 4 талбарыг оруулдаг. Хэрэглэгчийн нэр, имэйл, утасны дугаар API руу илгээгддэггүй (`ai.py:38-44`):

```python
    tags = ", ".join(entry.tags) if entry.tags else "байхгүй"
    user_message = (
        f"Огноо: {entry.day:%Y-%m-%d}\n"
        f"Мэдрэмж: {MOOD_NAMES.get(entry.mood, entry.mood)}\n"
        f"Шошго: {tags}\n"
        f"Тэмдэглэл: {entry.note or '(бичвэргүй)'}"
    )
```

**Мөр мөрөөр:**

- `tags = ", ".join(entry.tags) if entry.tags else "байхгүй"` — шошгуудыг таслалаар нийлүүлнэ, байхгүй бол «байхгүй».
- `f"Огноо: {entry.day:%Y-%m-%d}\n"` — тэмдэглэлийн өдөр.
- `f"Мэдрэмж: {MOOD_NAMES.get(entry.mood, entry.mood)}\n"` — 1–5 тооны оронд «Таатай» гэх мэт нэрийг илгээнэ. Ингэснээр загвар утгыг нь ойлгоно.
- `f"Шошго: {tags}\n"` — хэрэглэгчийн сонгосон шошгууд.
- `f"Тэмдэглэл: {entry.note or '(бичвэргүй)'}"` — бичвэр. Хоосон бол тэмдэглэгээ тавина. Хэрэглэгчийн нэр, имэйл, утас илгээгдэхгүй.

API дуудлага (`ai.py:47-59`):

```python
    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(retry_options=types.HttpRetryOptions(attempts=2)),
    )
    try:
        interaction = client.interactions.create(
            model=MODEL,
            system_instruction=SYSTEM_PROMPT,
            input=user_message,
            # minimal: бодох үйлдлийг хамгийн бага болгож, 300 токены хязгаарыг хариунд үлдээнэ
            generation_config={"max_output_tokens": MAX_OUTPUT_TOKENS, "thinking_level": "minimal"},
            timeout=TIMEOUT_SECONDS,
        )
```

**Мөр мөрөөр:**

- `client = genai.Client(api_key=api_key, ...)` — орчны хувьсагчаас уншсан түлхүүрээр Gemini client үүсгэнэ.
- `http_options=types.HttpOptions(retry_options=types.HttpRetryOptions(attempts=2))` — SDK-ийн анхны 4 оролдлогыг 2 болгож, хэрэглэгчийг удаан хүлээлгэхгүй.
- `client.interactions.create(` — Gemini-д нэг удаагийн хүсэлт илгээнэ.
- `model=MODEL` — `gemini-3.5-flash-lite`.
- `system_instruction=SYSTEM_PROMPT` — дээрх дүр ба хязгаарлалт.
- `input=user_message` — тэмдэглэлийн 4 талбар.
- `generation_config={"max_output_tokens": 300, "thinking_level": "minimal"}` — хариуны уртыг хязгаарлаж, бодох үйлдэлд токен зарцуулахыг хамгийн бага болгоно.
- `timeout=TIMEOUT_SECONDS` — 15 секундээс удвал алдаа гэж үзнэ.

Түлхүүрийг зөвхөн `GEMINI_API_KEY` орчны хувьсагчаас уншина. SDK анхнаасаа 4 удаа дахин оролддог тул вэб хүсэлтийг удаан хүлээлгэхгүйн тулд оролдлогыг 2 болгож хязгаарласан. `gemini-3.5-flash-lite` загварын бодох үйлдлийг (thinking) бүрэн унтраах боломжгүй тул хамгийн бага түвшин болох `minimal`-ийг сонгосон.

**Алдаа боловсруулалт.** Апп унахгүй, DB-д юу ч хадгалагдахгүй. Алдааны төрөл, HTTP статус код ба API-ийн мессежийг `explore.ai` logger-т `WARNING` түвшинд бичдэг (Vercel-ийн log дээр харагдана). API түлхүүр болон тэмдэглэлийн текстийг log-д бичдэггүй.

| Нөхцөл | Хаана баригдана | Хэрэглэгчид харагдах |
|---|---|---|
| `GEMINI_API_KEY` тохируулагдаагүй | `ai.py:34-36` → `AIUnavailable` | API дуудахгүй, «AI одоогоор хариулсангүй…» |
| Quota эсвэл хурдны хязгаар (HTTP 429) | `ai.py:60-66` → `AIRateLimited` | «Түр хугацаанд хэт олон хүсэлт гарлаа, дараа дахин оролдоно уу» |
| Сүлжээний алдаа, 15 секундээс хэтэрсэн, бусад 4xx/5xx | `ai.py:60-67` → `AIUnavailable` | «AI одоогоор хариулсангүй…» |
| Хоосон эсвэл дуусаагүй хариу (`status != "completed"`) | `ai.py:70-74` → `AIUnavailable` | «AI одоогоор хариулсангүй…» |
| Өнөөдөр 10 удаа хүссэн | `views.py:226-229` | API дуудахгүй, өдрийн хязгаарын мессеж |
| Тэмдэглэл ба шошго хоосон | `views.py:222-224` | API дуудахгүй, тусгай мессеж |
| Өөр хэрэглэгчийн тэмдэглэл | `views.py:221` | 404 |

**Тест.** Бодит API дуудахгүйн тулд view-ийн тестүүд `explore.views.reflect`-ийг, `ai.reflect()`-ийн тестүүд `explore.ai.genai.Client`-ийг `unittest.mock.patch`-аар орлуулсан. Амжилттай тохиолдол, алдаа, 429, өдрийн хязгаар, өөр хэрэглэгчийн тэмдэглэл, нэвтрээгүй хэрэглэгч, prompt ба `max_output_tokens`, түлхүүргүй үед API дуудагдахгүй байх, log-д түлхүүр ба тэмдэглэл бичигдэхгүй байх, хоосон хариу гэсэн тохиолдлуудыг 10 тестээр шалгасан (`explore/tests.py:167-282`).

**Хязгаарлалт.**

- **Хүлээлт:** Хүсэлт синхрон ажилладаг тул хэрэглэгч хариуг хүлээнэ. Хамгийн муу тохиолдолд 15 секундийн timeout × 2 оролдлого ≈ 30 секунд үргэлжилнэ. Vercel-ийн функцийн хугацааны хязгаараас хэтэрч болзошгүй.
- **Хариуны хэмжээ:** `max_output_tokens=300` тул урт хариу тасарч болно. Prompt нь 2–3 өгүүлбэр хүсдэг тул энэ хэмжээ хангалттай гэж тооцсон.
- **Түүх хадгалахгүй:** Тэмдэглэл бүр нэг л AI сэтгэгдэлтэй (`OneToOneField`). Дахин хүсэхэд өмнөх хариуг дарж бичнэ.
- **Үнэгүй түвшний quota:** Gemini API-ийн хязгаар нь API түлхүүр биш, Google Cloud төсөл бүрт тооцогддог. Өдрийн хязгаар нь Номхон далайн цагаар шөнө дунд шинэчлэгддэг. Апп-ын өдрийн 10 удаагийн хязгаар хэрэглэгч бүрт тооцогддог ч олон хэрэглэгч нийлээд төслийн quota-г дуусгаж болно.
- **Нууцлал:** Тэмдэглэлийн текст гуравдагч этгээдийн (Google) API руу илгээгдэнэ. Үнэгүй түвшинд энэ өгөгдөл бүтээгдэхүүн сайжруулахад ашиглагдаж болзошгүй. Хэрэглэгчид энэ тухай интерфейс дээр тусгайлан мэдэгддэггүй.
- **Мэргэжлийн туслалцаа биш:** AI-ийн хариу эмнэлгийн эсвэл сэтгэл зүйн зөвлөгөө биш. Prompt-оор хязгаарласан ч загварын хариуг 100% хянах боломжгүй.
- **Тест:** Автомат тестүүд API-г mock хийдэг. Бодит хариуны чанар ба монгол хэлний байдлыг API түлхүүртэй орчинд гараар шалгах шаардлагатай.

[SCREENSHOT: /journal/ — тэмдэглэл доорх «AI санал» товч ба гарч ирсэн AI сэтгэгдэл (card mint)]
[SCREENSHOT: API түлхүүргүй үед «AI одоогоор хариулсангүй…» алдааны мессеж]

---

## 8. Туршилт

### 8.1 Автомат тест

Бүх тест `explore/tests.py`-ийн `InnerMeFlows(TestCase)` класс дотор бий. Тест бүр түр зуурын хоосон DB дээр ажилладаг. AI-тай холбоотой тестүүд бодит Gemini API-г дууддаггүй, `explore.views.reflect` эсвэл `explore.ai.genai.Client`-ийг `mock.patch`-аар орлуулдаг.

| № | Тест | Шалгах зүйл |
|---|---|---|
| 1 | `test_public_pages_and_type_search` | 7 нийтийн хуудас 200 буцаана. 16 төрлийн хуудас бүр нэрээ харуулна. `/types/NOPE/` 404 буцаана. «infp» гэж хайхад зөвхөн тохирох төрөл гарна |
| 2 | `test_quiz_back_result_and_reset` | Хариултгүй илгээхэд алдаа гарна. «Буцах» дарахад өмнөх сонголт хадгалагдана. 20 асуултад хариулахад ENTJ гарч, бүх тэнхлэг 100% болно. Дахин эхлүүлэхэд хариултууд цэвэрлэгдэнэ |
| 3 | `test_zodiac_boundaries_and_invalid_date` | Ордын хил дээрх огноонууд (1/19, 1/20, 2/29, 3/20, 3/21, 12/21, 12/22) зөв орд руу орно. 4/31 гэх мэт байхгүй огноонд алдаа гарна |
| 4 | `test_journal_requires_login` | `/mood/`, `/journal/` нэвтрээгүй үед `/login/?next=…` руу чиглүүлнэ |
| 5 | `test_signup_login_logout_with_phone_and_email` | «99 11-22-33» нь `+97699112233` болж хадгалагдана. Гарсны дараа «+976 9911 2233»-аар нэвтэрч болно. Имэйлийг жижиг үсэг рүү хөрвүүлнэ |
| 6 | `test_signup_and_login_errors` | Давхар бүртгэл, буруу хэлбэрийн нэр, сул нууц үг, таарахгүй нууц үг, буруу нууц үгээр нэвтрэх тохиолдолд зөв алдаа гарна |
| 7 | `test_login_next_rejects_external_url` | `next=https://evil.example/` гэсэн гадаад холбоосыг үл тоож `/journal/` руу чиглүүлнэ |
| 8 | `test_journal_crud_filter_and_account_isolation` | Тэмдэглэл үүсгэх, харах, огноогоор шүүх, засах, устгах. Өөр хэрэглэгч засах, устгах гэвэл 404 авна |
| 9 | `test_entries_survive_new_login_session` | Өөр төхөөрөмжөөс (шинэ client) нэвтрэхэд тэмдэглэл харагдана |
| 10 | `test_invalid_entry_and_csrf` | Ирээдүйн огноотой тэмдэглэлийг хүлээж авахгүй. CSRF токенгүй POST 403 буцаана |
| 11 | `test_zodiac_detail_pages_and_card_links` | 12 орд бүрийн дэлгэрэнгүй ажиллана. `sign=99` гэвэл орд сонгогдохгүй |
| 12 | `test_quiz_result_saved_once_for_logged_in_user` | Нэвтэрсэн хэрэглэгч тест дуусгахад `QuizResult` яг 1 үүснэ. Үр дүнгийн хуудсыг refresh хийхэд давхардахгүй |
| 13 | `test_quiz_result_not_saved_for_anonymous` | Нэвтрээгүй хэрэглэгчийн үр дүн хадгалагдахгүй |
| 14 | `test_demo_fixture_loads_with_valid_links` | `loaddata demo` алдаагүй ажиллана: 12 тэмдэглэл (өөр өөр өдөр, зөв шошго), 3 үр дүн, 3 сэтгэгдэл. Demo хэрэглэгчийн нууц үг ашиглах боломжгүй |
| 15 | `test_custom_404_shows_message_and_nav` | 404 хуудас «олдсонгүй» гэсэн бичиг ба бүтэн цэсийг харуулна |
| 16 | `test_reflect_success_saves_reflection` | AI амжилттай хариулахад `Reflection` үүсч, журнал дээр харагдана |
| 17 | `test_reflect_failure_shows_error_and_saves_nothing` | AI алдаа өгөхөд мессеж гарч, юу ч хадгалагдахгүй |
| 18 | `test_reflect_other_users_entry_is_404` | Өөр хэрэглэгчийн тэмдэглэлд AI санал авах гэвэл 404 буцаж, AI дуудагдахгүй |
| 19 | `test_reflect_requires_login` | Нэвтрээгүй бол login руу чиглүүлж, AI дуудагдахгүй |
| 20 | `test_admin_login_page` | `/admin/login/` 200 буцаана |
| 21 | `test_result_has_detailed_sections_for_every_type` | 16 төрөл бүрийн хуудсанд «Суралцах ба ажиллах хэв маяг» хэсэг байна |
| 22 | `test_reflect_rate_limited_shows_specific_message` | Gemini 429 (quota) алдаа өгөхөд «Түр хугацаанд хэт олон хүсэлт гарлаа…» мессеж гарч, юу ч хадгалагдахгүй |
| 23 | `test_reflect_daily_limit_per_user` | 10 удаа AI санал авсны дараа 11 дэх удаад хязгаарын мессеж гарч, AI дуудагдахгүй. Өчигдрийн тоолол өнөөдөрт нөлөөлөхгүй |
| 24 | `test_ai_reflect_sends_prompt_and_limits_tokens` | `ai.reflect()` нь `GEMINI_API_KEY`, загвар, system instruction, `max_output_tokens=300`-ийг дамжуулж, хэрэглэгчийн нэрийг илгээхгүй |
| 25 | `test_ai_reflect_without_key_does_not_call_api` | Түлхүүргүй үед `AIUnavailable` өгч, API client үүсгэхгүй |
| 26 | `test_ai_reflect_429_raises_rate_limited_and_logs_safely` | 429 алдаа `AIRateLimited` болж, log-д статус ба мессеж бичигдэнэ. Түлхүүр ба тэмдэглэлийн текст бичигдэхгүй |
| 27 | `test_ai_reflect_other_errors_and_empty_reply_are_unavailable` | Timeout, хоосон хариу, дуусаагүй (`incomplete`) хариу `AIUnavailable` болно |

### 8.2 Тестийн үр дүн

2026-12-11-нд локал орчинд (Windows 11, Python 3.14.2, Django 5.2.19) ажиллуулсан бодит үр дүн:

```text
> .\.venv\Scripts\python.exe manage.py check
System check identified no issues (0 silenced).

> .\.venv\Scripts\python.exe manage.py test
Found 27 test(s).
...
Ran 27 tests in 16.647s

OK
```

27 тест бүгд амжилттай давсан. Ажиллуулах үед `staticfiles\` хавтас байхгүй гэсэн WhiteNoise-ийн анхааруулга гарсан. Энэ нь `collectstatic` хийгээгүйгээс болдог бөгөөд тестийн үр дүнд нөлөөлөөгүй.

Нэмэлтээр `DJANGO_DEBUG=0` горимд сервер асааж `/types/NOPE/`-ийг нээхэд 404 статус, «Хуудас олдсонгүй» гарчиг ба бүтэн цэс гарч, `style.css` 200 буцаасан.

[SCREENSHOT: Terminal дээрх `manage.py test` командын үр дүн]

### 8.3 Responsive туршилт

Браузерын хөгжүүлэгчийн хэрэгслийн (DevTools) responsive горимоор туршина. «Хүлээгдэж буй үр дүн» баганыг `style.css`-ийн `@media` дүрмүүдээс (§7.5) бөглөсөн. «Бодит үр дүн» баганыг та туршаад бөглөнө.

| Хуудас | Өргөн | Хүлээгдэж буй үр дүн (CSS-ээс) | Бодит үр дүн |
|---|---|---|---|
| Бүх хуудас — цэс | 390px | Цэс нуугдаж «Цэс» товч гарна. Дарахад нээгдэж, Esc дарахад хаагдана | [ЭНД БИЧНЭ] |
| Бүх хуудас — цэс | 768px | Цэс нэг мөрөнд харагдана (`gap:13px`) | [ЭНД БИЧНЭ] |
| Бүх хуудас — цэс | 1280px | Цэс бүтнээрээ харагдана | [ЭНД БИЧНЭ] |
| Нүүр | 390px | Hero 1 багана, «гурван зам» картууд 1 багана, мэдрэмжийн сонголт 3 багана | [ЭНД БИЧНЭ] |
| Нүүр | 768px | 4 төрлийн карт 2 багана, hero 2 багана | [ЭНД БИЧНЭ] |
| Нүүр | 1280px | 4 төрлийн карт 4 багана, «гурван зам» 3 багана | [ЭНД БИЧНЭ] |
| Тест | 390px | 7 тойрог нэг мөрөнд, хэмжээ нь `clamp()`-ээр багасна | [ЭНД БИЧНЭ] |
| Тест | 768px / 1280px | 7 тойрог нэг мөрөнд, бүтэн хэмжээгээр | [ЭНД БИЧНЭ] |
| Зан төлөв | 390px / 768px / 1280px | Картын тор 1 → 2 → 4 багана | [ЭНД БИЧНЭ] |
| Мэдрэмж | 390px | Форм ба хажуугийн карт доошоо дараалж, мэдрэмж 3 баганад | [ЭНД БИЧНЭ] |
| Мэдрэмж | 768px | Форм 1 багана, хажуугийн 2 карт 2 баганад | [ЭНД БИЧНЭ] |
| Мэдрэмж | 1280px | Форм ба хажуугийн хэсэг 2 баганад, мэдрэмж 5 баганад | [ЭНД БИЧНЭ] |
| Миний тэмдэглэл | 390px | Долоо хоногийн 7 нүд нэг мөрөнд (`gap:4px`), статистик `auto-fit`-ээр доошоо шилжинэ, товчнууд багтахгүй бол шинэ мөрөнд | [ЭНД БИЧНЭ] |
| Миний тэмдэглэл | 768px / 1280px | 7 нүд нэг мөрөнд, 3 статистик нэг мөрөнд | [ЭНД БИЧНЭ] |
| Зурхай | 390px / 768px / 1280px | Ордын карт 1 → 2 → 4 багана | [ЭНД БИЧНЭ] |
| Footer | 390px | 1 багана | [ЭНД БИЧНЭ] |

[SCREENSHOT: 390px — Нүүр ба нээлттэй цэс]
[SCREENSHOT: 768px — Зан төлөвийн хуудас]
[SCREENSHOT: 1280px — Миний тэмдэглэл]

### 8.4 Олдсон алдаа ба засвар

Хөгжүүлэлт, туршилтын явцад олдсон алдаа, дутагдал ба тэдгээрийн засвар. «Commit» баганад засвар орсон commit-ийг заасан.

| № | Алдаа / дутагдал | Шалтгаан | Засвар | Commit |
|---|---|---|---|---|
| 1 | Тестийн үр дүнгийн хуудсыг refresh хийх бүрд `QuizResult` давхар үүсэх эрсдэлтэй байсан | Үр дүнг GET хүсэлттэй хуудсанд хадгалбал хуудас дахин ачаалагдах бүрд шинэ мөр нэмэгдэнэ | Хадгалалтыг зөвхөн сүүлийн хариултын POST-д шилжүүлж, дараа нь redirect хийсэн (`views.py:50-56`). `test_quiz_result_saved_once_for_logged_in_user` тест refresh-ийг шалгана | `ee04d18` |
| 2 | `DEBUG=False` үед 404 хуудасны цэс хоосон гарсан | Django-гийн `handler404` нь `page()` helper-ээр дамжихгүй тул `nav` хувьсагч template-д ирээгүй | Өөрийн `not_found` view бичиж `NAV`-ыг дамжуулсан (`views.py:246-248`). `test_custom_404_shows_message_and_nav` тест цэсний холбоосыг шалгана | `05dc171` |
| 3 | Supabase-ийн transaction pooler-оор холбогдоход prepared statement-ийн алдаа гарах эрсдэлтэй | Pooler нь холболтыг хүсэлт бүрд сольдог тул psycopg-ийн prepared statement ажиллахгүй | `OPTIONS["prepare_threshold"] = None`, `DISABLE_SERVER_SIDE_CURSORS = True`, `conn_max_age=0`. `ssl_require`-ийн `sslmode`-ыг дарж бичихгүйн тулд `setdefault`-аар нэмсэн (`settings.py:47-55`) | `e8504c0` |
| 4 | AI-ийн хариу хоосон эсвэл дутуу ирж болох байсан | Загварын бодох үйлдэл (thinking) 300 токены хязгаарыг идэж, хариунд токен үлдэхгүй байх | `thinking_level: "minimal"` болгож, `status != "completed"` эсвэл хоосон хариуг `AIUnavailable` гэж барьсан (`ai.py:57, 70-74`) | `fd4713c` |
| 5 | AI алдаа гарахад хэрэглэгч удаан хүлээх | SDK анхнаасаа 4 удаа дахин оролддог тул 15 секундийн timeout-тэй үед минут орчим хүлээлгэнэ | Оролдлогыг 2 болгож хязгаарласан (`ai.py:47-50`) | `fd4713c` |
| 6 | Нэг хэрэглэгч AI-ийн үнэгүй quota-г дангаараа дуусгах боломжтой байсан | AI хүсэлтийн тоонд хязгаар байгаагүй | `AIUsage` загвар ба өдөрт 10 удаагийн хязгаар. Тоог `F("count")+1`-ээр DB дотор нэмдэг тул зэрэг ирсэн хүсэлтэд тоо алдагдахгүй (`views.py:226-230`) | `fd4713c` |
| 7 | Тайлан, ERD-д AI-г Claude гэж бичсэн хэвээр байсан | Gemini руу шилжүүлэхэд баримт бичгийг шинэчлээгүй | Тайлангийн 2, 5, 6, 9-р бүлэг, `erd.md`, `erd.dbml`-ийг Gemini болгосон | энэ хувилбар |
| 8 | `EntryForm` нь `forms.Form` байсан тул view дотор талбар бүрийг `setattr`-аар гараар хуулдаг байсан | Загвар өөрчлөгдөхөд форм, view хоёуланг нь засах шаардлагатай | `ModelForm` болгож, `form.save(commit=False)`-оор хадгалдаг болгосон (`forms.py:11-28`, `views.py:153-170`). 27 тест бүгд давсан | энэ хувилбар |
| 9 | `Entry`-д `__str__` байхгүй тул admin-д «Entry object (9001)» гэж харагддаг байсан. `Reflection`, `AIUsage`-д `Meta.ordering` байгаагүй, `AIUsage` admin-д бүртгэлгүй байсан | Загвар нэмэхдээ орхигдсон | `__str__`, `ordering` нэмж migration `0005_meta_ordering` үүсгэсэн. `AIUsageAdmin` бүртгэсэн (`admin.py:29-35`) | энэ хувилбар |

---

## 9. Дүгнэлт

Бие даалт №2-ын хүрээнд InnerMe аппыг дараах байдлаар өргөжүүлсэн:

- **Өгөгдлийн загвар:** `QuizResult`, `Reflection`, `AIUsage` гэсэн 3 загвар нэмж, 5 хүснэгт ба 4 холбоостой болгосон. Бүх загвар `__str__`, `Meta.ordering`-той, admin-д бүртгэлтэй.
- **Удирдлага ба demo өгөгдөл:** Django admin, `demo.json` fixture нэмсэн.
- **Байршуулалт:** Vercel ба Supabase-д тохирох тохиргоог хийсэн.
- **AI:** Gemini API-г тэмдэглэл бүрт дүгнэлт ба санал өгөх хэлбэрээр нэгтгэсэн. Хэрэглэгч бүрт өдөрт 10 удаагийн хязгаартай. Түлхүүргүй эсвэл алдаа гарсан үед апп эвдрэхгүй.
- **Баримт бичиг:** ERD, sitemap, тайланг бүрдүүлж, автомат тестийн тоог 12-оос 27 болгосон.

**Хязгаарлалт ба цаашдын ажил.** Кодоос харагдах зүйлс:

- **AI-ийн хүлээлт:** AI-ийн хүсэлт синхрон тул хэрэглэгч 30 секунд хүртэл хүлээж болзошгүй. Арын процесс эсвэл streaming ашиглаж сайжруулах боломжтой.
- **AI-ийн нийт quota:** Хэрэглэгч бүрт өдөрт 10 удаагийн хязгаар бий ч олон хэрэглэгч нийлээд Gemini төслийн үнэгүй quota-г дуусгаж болно.
- **Тестийн үр дүнгийн түүх:** `QuizResult` хадгалагддаг ч хэрэглэгчид өөрийн өмнөх үр дүнг харуулах хуудас хараахан алга.
- **Demo хэрэглэгч:** Нууц үг нь ашиглах боломжгүй тул түүгээр шууд нэвтэрч болохгүй. Admin-аар л харна.
- **Бодит AI туршилт:** Бодит Gemini API-тай хийх төгсгөлийн (end-to-end) туршилтыг API түлхүүртэй орчинд гараар хийх шаардлагатай.

[ЭНД БИЧНЭ: Энэ даалгавраас юу сурсан, хамгийн хэцүү байсан зүйл, хувийн дүгнэлт]

---

## 10. Ашигласан материал

1. Django Software Foundation. *Django 5.2 documentation*. https://docs.djangoproject.com/en/5.2/
2. Django. *Writing your first Django app / Testing tools*. https://docs.djangoproject.com/en/5.2/topics/testing/tools/
3. WhiteNoise documentation. https://whitenoise.readthedocs.io/
4. dj-database-url. https://github.com/jazzband/dj-database-url
5. Psycopg 3 documentation. https://www.psycopg.org/psycopg3/docs/
6. Supabase. *Connecting to your database (connection pooler)*. https://supabase.com/docs/guides/database/connecting-to-postgres
7. Vercel. *Python Runtime*. https://vercel.com/docs/functions/runtimes/python
8. Google. *Gemini API documentation*. https://ai.google.dev/gemini-api/docs
9. Google. *python-genai (google-genai SDK)*. https://github.com/googleapis/python-genai
10. Mermaid. *Entity Relationship Diagrams / Flowcharts*. https://mermaid.js.org/
11. DBML. *Database Markup Language*. https://dbml.dbdiagram.io/docs/
12. 16Personalities. *Personality Types*. https://www.16personalities.com/personality-types
13. Astro.com. *Horoscopes*. https://www.astro.com/horoscope

[ЭНД БИЧНЭ: хандсан огноо, багшийн заасан эшлэлийн хэлбэр (APA гэх мэт), бусад ашигласан материал]

---

## 11. Хавсралт

| Зүйл | Холбоос / Байршил |
|---|---|
| GitHub репозитор | [ЭНД БИЧНЭ: GitHub холбоос] |
| Vercel дээрх сайт | [ЭНД БИЧНЭ: https://….vercel.app] |
| Figma дизайн | `README.md`-д бүртгэгдсэн холбоос: https://www.figma.com/design/XPjdNJJQchgAD4ShguIrV6/Untitled?node-id=0-1 |
| ERD | `docs/erd.dbml`, `docs/erd.md` |
| Sitemap | `docs/sitemap.md` |
| Demo өгөгдөл | `explore/fixtures/demo.json` (`python manage.py loaddata demo`) |
| Тест | `explore/tests.py` (`python manage.py test`) |
| Суулгах заавар ба env хувьсагч | `README.md` |

[SCREENSHOT: GitHub репозиторын нүүр хуудас]
[SCREENSHOT: Vercel дээрх deployment амжилттай болсон байдал]
