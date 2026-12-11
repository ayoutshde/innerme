# InnerMe

Web & AI хичээлийн бие даалт №2. Зан төлөвийн 20 асуулттай (7 тойргоор хариулдаг) тест, 16 төрлийн дэлгэрэнгүй лавлах, 12 ордын дэлгэрэнгүй тайлбар, хэрэглэгчийн бүртгэл, мэдрэмжийн тэмдэглэл болон тэмдэглэлд AI санал өгөх модуль бүхий монгол хэлтэй Django веб.

## Windows PowerShell дээр асаах

ZIP-ийг задлаад `manage.py` байгаа **innerme** хавтсыг VS Code-оор нээнэ. Terminal дээр:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver 8001
```

Браузераар **http://127.0.0.1:8001/** хаягт орно. Серверийг Ctrl+C дарж зогсооно. 8001 ашиглагдаж байвал өөр сул порт сонгоно.

## Шалгах

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test
```

1. Нүүрээс тест рүү ороод 20 асуултад хариул. Өмнөх асуултын сонголт хэвээр үлдэхийг, үр дүнгээс төрлийн дэлгэрэнгүй рүү орж болохыг шалга.
2. Зан төлөв дээр `INFP` гэж хай. Зурхай дээр 3 сарын 20, 21-нийг сонгоод өөр орд гарахыг шалга.
3. Мэдрэмж дээр жишээ тэмдэглэл хадгал. Тэмдэглэлээ жагсаалтаас харах, огноогоор шүүх, засах, устгах боломжтой.
4. Браузерын responsive горимоор 390 px өргөн сонгон цэс нээж, картууд шинэ мөрөнд шилжихийг үз.

## Кодын зураглал

| Файл | Үүрэг |
|---|---|
| `config/settings.py` | Django тохиргоо, SQLite (локал) эсвэл DATABASE_URL байвал PostgreSQL, static, session |
| `explore/urls.py` | Хуудас ба үйлдлийн URL |
| `explore/views.py` | Тест, хайлт, орд, тэмдэглэл боловсруулах |
| `explore/data.py` | Асуулт, онооны алгоритм, 16 төрөл, 12 ордын агуулга |
| `explore/forms.py` | Тэмдэглэлийн өгөгдлийг сервер дээр шалгах |
| `explore/models.py` | Тэмдэглэлийн өгөгдлийн бүтэц |
| `explore/templates/explore/` | Хуудасны HTML, дахин ашиглах цэс, карт |
| `explore/static/explore/` | Flexbox, Grid, media query, гар утасны цэс, Figma дүрслэл |
| `explore/tests.py` | 27 автомат тест |

Тэмдэглэл өгөгдлийн санд хадгалагдаж, нэвтэрсэн хэрэглэгчийн бүртгэлтэй (`Entry.user`) холбогдоно. Хэрэглэгч зөвхөн өөрийн тэмдэглэлийг харна, өөр браузераас нэвтэрсэн ч тэмдэглэл нь хадгалагдсан хэвээр байна. ZIP-д жишээ өгөгдлийн сан, хэрэглэгчийн тэмдэглэл, виртуал орчин ороогүй. Тест нь албан ёсны MBTI үнэлгээ биш; зурхай нь сонирхлын агуулга.

Figma: https://www.figma.com/design/XPjdNJJQchgAD4ShguIrV6/Untitled?node-id=0-1

## Vercel

`vercel.json`, `whitenoise` тохиргоо орсон. Vercel дээр `DJANGO_DEBUG=0`, `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS=.vercel.app` хувьсагчийг тохируулна. `DATABASE_URL` байвал PostgreSQL (Supabase) ашиглана, байхгүй бол локал SQLite (`db.sqlite3`) ашиглана.

## Бие даалт №2: Vercel + Supabase орчны хувьсагч

Vercel → Project → Settings → Environment Variables хэсэгт тохируулна. Нууц утгыг кодонд эсвэл репод хэзээ ч бичихгүй.

| Хувьсагч | Жишээ утга | Тайлбар |
|---|---|---|
| `DATABASE_URL` | `postgresql://<user>:<password>@<host>:6543/postgres` | Supabase-ийн connection pooler URL. Байвал PostgreSQL (SSL-тэй) ашиглана, байхгүй бол локал SQLite |
| `DJANGO_SECRET_KEY` | (урт санамсаргүй мөр) | `DJANGO_DEBUG=0` үед заавал хэрэгтэй, байхгүй бол апп асахгүй |
| `DJANGO_DEBUG` | `0` | Production-д `0`. Байхгүй бол `1` (локал хөгжүүлэлт) |
| `DJANGO_ALLOWED_HOSTS` | `.vercel.app` | Таслалаар салгасан домэйнууд. Анхны утга нь `localhost,127.0.0.1,[::1]` |
| `GEMINI_API_KEY` | (Google AI Studio-оос авна) | AI санал авахад хэрэгтэй. Байхгүй бол «AI одоогоор хариулсангүй…» мессеж гарч, апп бусад талаараа хэвийн ажиллана |

`DJANGO_CSRF_TRUSTED_ORIGINS` нь сонголттой хувьсагч. `https://*.vercel.app` үргэлж зөвшөөрөгдсөн бөгөөд өөр домэйн ашиглавал таслалаар салгаж нэмнэ (жишээ нь `https://innerme.mn`).

Vercel дээр апп асах бүрд `config/wsgi.py` нь `migrate`-ийг автоматаар ажиллуулна. Supabase-ийн pooler-т зориулж `settings.py` нь `prepare_threshold = None`, `DISABLE_SERVER_SIDE_CURSORS = True`, `conn_max_age=0` тохиргоотой.

Локалд түлхүүрийг зөвхөн тухайн terminal session-д тохируулна:

```powershell
$env:GEMINI_API_KEY="<таны түлхүүр>"
.\.venv\Scripts\python.exe manage.py runserver 8001
```

## AI модуль (тэмдэглэлд санал)

Нэвтэрсэн хэрэглэгч «Миний тэмдэглэл» хуудсан дээр тэмдэглэл бүрийн доорх **AI санал** товчийг дарахад Gemini 2–3 өгүүлбэрийн дүгнэлт ба нэг жижиг санал буцаана. Хариу `Reflection` хүснэгтэд хадгалагдаж, тэмдэглэлийн доор харагдана.

- **Код:** `explore/ai.py` (`reflect()`, `AIUnavailable`, `AIRateLimited`), `explore/views.py` (`reflect_view`), URL нь `POST /journal/<pk>/reflect/`.
- **SDK ба загвар:** Албан ёсны `google-genai` SDK (`client.interactions.create`), `gemini-3.5-flash-lite` (Gemini API-ийн үнэгүй түвшинд байдаг), `max_output_tokens=300`, `thinking_level="minimal"`, timeout 15 секунд, нийт 2 оролдлого.
- **Prompt:** Монголоор, зөөлөн, дэмжлэгтэй өнгөөр хариулна. Онош тавихгүй, эмнэлгийн зөвлөгөө өгөхгүй.
- **API руу илгээх өгөгдөл:** Тэмдэглэлийн огноо, мэдрэмж, шошго, бичвэр. Хэрэглэгчийн нэр, имэйл, утасны дугаар илгээгдэхгүй.
- **Нөхцөл:** Зөвхөн өөрийн тэмдэглэлд ажиллана (бусдынх 404). Бичвэр ба шошго хоёулаа хоосон бол API дуудахгүй.
- **Алдаа:** Түлхүүр байхгүй, сүлжээний алдаа, timeout, хоосон эсвэл дуусаагүй хариу гарвал апп унахгүй, «AI одоогоор хариулсангүй…» мессеж гарна. Quota/429 алдаа гарвал «Түр хугацаанд хэт олон хүсэлт гарлаа, дараа дахин оролдоно уу» гэж харуулна. Алдааны төрөл ба мессежийг `explore.ai` logger-т бичдэг. API түлхүүр ба тэмдэглэлийн текстийг log-д бичдэггүй.
- **Өдрийн хязгаар:** Хэрэглэгч бүр өдөрт хамгийн ихдээ 10 удаа AI санал хүснэ (`AI_DAILY_LIMIT`, `AIUsage` загвар). Амжилтгүй оролдлого ч тоологдоно.
- **Нууцлал:** Gemini API-ийн үнэгүй түвшинд илгээсэн өгөгдлийг Google бүтээгдэхүүнээ сайжруулахад ашиглаж болзошгүй тул энэ тохиргоо зөвхөн демо зориулалттай.
- **Дахин хүсэх:** Тэмдэглэл бүр нэг сэтгэгдэлтэй. Дахин дарахад өмнөхийг шинэчилнэ.
- **Тест:** Тестүүд бодит API дууддаггүй, `explore.views.reflect` эсвэл `explore.ai.genai.Client`-ийг mock хийнэ.

## Demo өгөгдөл ба admin

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py loaddata demo
```

`explore/fixtures/demo.json` нь `demo` хэрэглэгч, 12 тэмдэглэл (2026-11-30 … 12-11), 3 тестийн үр дүн, 3 AI сэтгэгдлийг ачаална. `demo` хэрэглэгчийн нууц үг ашиглах боломжгүй тул түүгээр нэвтрэх боломжгүй. Өгөгдлийг `/admin/`-аар харна. Admin-д нэвтрэхийн тулд эхлээд `manage.py createsuperuser`-ээр superuser үүсгэнэ.

## Баримт бичиг

- `docs/erd.dbml`, `docs/erd.md`: өгөгдлийн сангийн ERD.
- `docs/sitemap.md`: бүх URL ба нэвтрэх шаардлага.
- `docs/report.md`: Бие даалт №2-ын тайлан.
