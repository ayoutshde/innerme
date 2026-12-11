<!-- Бие даалт №2 — тайлангийн 5, 6, 7-р бүлэг. Бусад бүлгийг тусад нь нэмнэ. -->

## 5. Системийн шинжилгээ

### 5.1 Функциональ шаардлага

| № | Шаардлага | Хэрэгжүүлсэн газар |
|---|---|---|
| FR-1 | Хэрэглэгч имэйл эсвэл утасны дугаараар бүртгүүлж, нэвтэрч, гарах | `/signup/`, `/login/`, `/logout/` — `explore/forms.py`, `explore/views.py:120-149` |
| FR-2 | 20 асуулттай зан төлөвийн тест өгч, 4 үсэгт код ба тайлбар авах. Асуултын хооронд урагш, хойш шилжиж, тестийг дахин эхлүүлэх | `/test/`, `/test/result/` — `views.quiz`, `views.result` |
| FR-3 | Нэвтэрсэн хэрэглэгчийн тестийн үр дүнг хадгалах | `QuizResult` загвар, `explore/views.py:48-54` |
| FR-4 | 16 зан төлөвийг жагсааж, код, нэр, тайлбараар хайх. Төрөл бүрийн дэлгэрэнгүй хуудас | `/types/`, `/types/<code>/` |
| FR-5 | Төрсөн сар, өдрөөр зурхайн ордоо олох, орд бүрийн дэлгэрэнгүйг харах | `/zodiac/` |
| FR-6 | Мэдрэмжийн тэмдэглэл үүсгэх, харах, засах, устгах (CRUD) | `/mood/`, `/journal/`, `/journal/<pk>/edit/`, `/journal/<pk>/delete/` |
| FR-7 | Тэмдэглэлийг огнооны хязгаараар шүүх, долоо хоногийн тойм ба статистик харах | `views.journal` |
| FR-8 | Тэмдэглэл дээр AI-аас богино дүгнэлт ба санал авч хадгалах | `/journal/<pk>/reflect/`, `explore/ai.py`, `Reflection` загвар |
| FR-9 | Админ бүх өгөгдлийг харах, шүүх, хайх | `/admin/`, `explore/admin.py` |
| FR-10 | Олдоогүй хуудсанд цэстэй, ойлгомжтой 404 хуудас харуулах | `handler404`, `explore/templates/explore/404.html` |

### 5.2 Функциональ бус шаардлага

| Ангилал | Шаардлага | Хэрхэн хангасан |
|---|---|---|
| Аюулгүй байдал | Хэрэглэгч зөвхөн өөрийн тэмдэглэлийг харж, өөрчилнө | Бүх хандалт `own_entries()` (`views.py:112-113`)-ээр шүүгдэнэ. Бусдынх 404 буцаана |
| Аюулгүй байдал | POST хүсэлт CSRF токентой байна. Гадагш чиглүүлэх (open redirect) боломжгүй | `CsrfViewMiddleware`, `{% csrf_token %}`, `safe_next()` (`views.py:115-118`) |
| Аюулгүй байдал | Нууц утгууд кодонд бичигдэхгүй | `DJANGO_SECRET_KEY`, `DATABASE_URL`, `ANTHROPIC_API_KEY`-ийг орчны хувьсагчаас уншина. `DEBUG=0` үед түлхүүргүй бол програм асахгүй (`settings.py:7-11`) |
| Аюулгүй байдал | Сул нууц үгийг хүлээж авахгүй | Django-гийн 4 password validator (`settings.py:58-62`) |
| Найдвартай байдал | AI ажиллахгүй үед апп эвдрэхгүй | 15 секундийн timeout, алдааг барьж хэрэглэгчид мессеж харуулна (`views.py:224-228`) |
| Гүйцэтгэл | Журналын хуудас тэмдэглэл бүрт нэмэлт query хийхгүй | `select_related("reflection")` (`views.py:174`) |
| Гүйцэтгэл | Serverless орчинд DB холболт хуримтлагдахгүй | `conn_max_age=0`, pooler-т зориулсан тохиргоо (`settings.py:47-55`) |
| Responsive | 360px-ээс том дэлгэц дээр зөв харагдана | `@media` 950/720/360px (`style.css:101-103`) |
| Хүртээмж | Гараар болон дэлгэц уншигчаар ашиглах боломжтой | «Агуулга руу алгасах» холбоос, `aria-current`, `aria-expanded`, Esc товчоор цэс хаах (`ui.js:10-15`), `prefers-reduced-motion` |
| Хэл ба цаг | Монгол хэл, Улаанбаатарын цаг | `LANGUAGE_CODE = "mn"`, `TIME_ZONE = "Asia/Ulaanbaatar"` |
| Засвар үйлчилгээ | Гол урсгалууд автомат тесттэй | `explore/tests.py`: 21 тест |

### 5.3 Сайтын бүтэц (Sitemap)

Сайтын бүх URL-ийг [`docs/sitemap.md`](sitemap.md)-д Mermaid flowchart ба хүснэгтээр харуулсан. Хуудсууд гурван бүлэгт хуваагдана:

- **Нийтийн хуудсууд:** нүүр, тест ба үр дүн, зан төлөвийн төрлүүд, зурхай, тухай, бүртгүүлэх, нэвтрэх. Тест нийтэд нээлттэй боловч нэвтэрсэн хэрэглэгчийн үр дүнг л хадгална (FR-3).
- **Нэвтрэх шаардлагатай хуудсууд:** `/mood/`, `/journal/`, засах, устгах, AI санал. Нэвтрээгүй хэрэглэгчийг `/login/?next=…` руу чиглүүлж, нэвтэрсний дараа анх хүссэн хуудас руу нь буцаана.
- **Admin:** `/admin/`, зөвхөн `is_staff=True` хэрэглэгчид.

Sitemap-ийн сумнууд POST хийсний дараах redirect-үүдийг харуулдаг (Post/Redirect/Get загвар). Жишээ нь тэмдэглэл хадгалах, устгах, AI санал авсны дараа бүгд `/journal/` руу буцна. Ингэснээр хуудсыг refresh хийхэд форм дахин илгээгдэхгүй.

[SCREENSHOT: docs/sitemap.md-ийн Mermaid flowchart-ийн зураг]

### 5.4 Өгөгдлийн загвар (ERD)

ERD-г [`docs/erd.md`](erd.md) (Mermaid) ба [`docs/erd.dbml`](erd.dbml) (dbdiagram.io)-д зурсан. 4 хүснэгт ба 3 холбоос бий:

- **User → Entry (1:N):** Нэг хэрэглэгч олон тэмдэглэлтэй. Хэрэглэгч устахад тэмдэглэлүүд нь хамт устна (CASCADE).
- **User → QuizResult (1:N):** Нэг хэрэглэгч тестийг олон удаа өгч болох тул бүх үр дүн хадгалагдана.
- **Entry → Reflection (1:0..1):** Тэмдэглэл бүр хамгийн ихдээ нэг AI сэтгэгдэлтэй. Дахин хүсэхэд шинэ мөр нэмэхгүй, одоо байгааг нь шинэчилнэ.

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
│   ├── models.py            # Entry, QuizResult, Reflection
│   ├── views.py             # Бүх хуудасны view
│   ├── forms.py             # EntryForm, SignupForm, LoginForm
│   ├── urls.py              # 15 URL, namespace "explore"
│   ├── admin.py             # 3 загварын admin бүртгэл
│   ├── ai.py                # Claude API-тай ажиллах модуль
│   ├── data.py              # Тест, 16 төрөл, зурхай, мэдрэмжийн тогтмол өгөгдөл
│   ├── tests.py             # 21 тест
│   ├── fixtures/demo.json   # Demo өгөгдөл (loaddata demo)
│   ├── migrations/          # 0001_initial, 0002_entry_user, 0003_quizresult_reflection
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
| **Anthropic Claude API** | AI | `claude-haiku-5-5` загвар нь тэмдэглэлд богино дүгнэлт ба санал өгнө (`explore/ai.py`) |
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
| anthropic | `>=2.20` | 2.20.0 | Claude API-ийн албан ёсны Python SDK |

---

## 7. Хэрэгжүүлэлт

### 7.1 Models, migration, admin

**Models.** `explore/models.py`-д 3 загвар бий. Хэрэглэгчид Django-гийн суурь `User` загварыг ашигласан.

`explore/models.py:5-14` — `Entry`:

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
```

- `mood`-ийн сонголтуудыг `data.MOODS`-аас үүсгэдэг. Тиймээс template-д `entry.get_mood_display` нь «Таатай» гэх мэт нэрийг шууд буцаана.
- `tags` нь JSON жагсаалт тул нэмэлт хүснэгтгүйгээр олон шошго хадгална.
- `user` нь `editable=False` тул форм хэзээ ч эзэмшигчийг өөрчлөхгүй.

`explore/models.py:30-38` — `Reflection` (1:1 холбоос):

```python
class Reflection(models.Model):
    # Нэг тэмдэглэлд харгалзах нэг эргэцүүлэл (1:1 холбоос)
    entry = models.OneToOneField(Entry, on_delete=models.CASCADE, related_name="reflection")
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
```

**Migration.** Загварын өөрчлөлт бүрийг `makemigrations` ажиллуулж үүсгэсэн 3 файлаар хянадаг:

| Файл | Агуулга |
|---|---|
| `0001_initial.py` | `Entry` хүснэгт |
| `0002_entry_user.py` | `Entry.user` FK нэмсэн (бүртгэлтэй болсны дараа) |
| `0003_quizresult_reflection.py` | `QuizResult`, `Reflection` хүснэгтүүд |

`explore/migrations/0003_quizresult_reflection.py:10-13` — хамаарал:

```python
    dependencies = [
        ('explore', '0002_entry_user'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]
```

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

`QuizResult` (`code`-оор шүүнэ) ба `Reflection` (`text`, `entry__note`-оор хайна) мөн адил бүртгэгдсэн (`admin.py:13-26`). `user__username` гэх мэт холбоосоор хайх боломжтой.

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

`explore/urls.py:4-16` — `app_name`-ээр namespace үүсгэж, path converter ашигласан:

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

- `<int:pk>` нь зөвхөн тоо хүлээж авна, `<str:code>` нь INFP гэх мэт кодыг view руу дамжуулна.
- Шинэ тэмдэглэл (`/mood/`) ба засах (`/journal/<pk>/edit/`) нь нэг `views.mood`-ийг хуваалцдаг. `pk` байгаа эсэхээр аль горим болохыг ялгана.
- Template-д URL-ийг хатуу бичихгүй, `{% url 'explore:edit' entry.pk %}` гэж нэрээр нь үүсгэнэ.

### 7.3 Views

Бүх view функцэн хэлбэртэй. HTTP аргыг decorator-оор хязгаарласан: `@require_safe` (GET/HEAD), `@require_POST`, `@require_http_methods`. Хуудас бүрт цэс дамжуулах ажлыг `page()` helper гүйцэтгэнэ (`views.py:21-22`):

```python
def page(request, template, active, **context):
    return render(request, f"explore/{template}.html", {"active":active,"nav":NAV,**context})
```

**CRUD.** Хэрэглэгч зөвхөн өөрийн тэмдэглэлд хандана (`views.py:112-113`):

```python
def own_entries(request):
    return Entry.objects.filter(user=request.user)
```

| Үйлдэл | View | Гол мөр |
|---|---|---|
| Create | `mood` (pk байхгүй) | `Entry.objects.create(user=request.user,**form.cleaned_data)` (`views.py:165`) |
| Read | `journal` | `own_entries(request).select_related("reflection")` (`views.py:174`) |
| Update | `mood` (pk-тай) | `setattr(entry,field,value)` … `entry.save()` (`views.py:160-163`) |
| Delete | `delete` | GET дээр баталгаажуулах хуудас, POST дээр `entry.delete()` (`views.py:208-214`) |

`get_object_or_404(own_entries(request),pk=pk)` (`views.py:154, 209, 220`) нь өөр хэрэглэгчийн тэмдэглэлд хандахад 404 буцаана. Тэр тэмдэглэл байгаа эсэх нь ч ил гарахгүй.

**Хайлт.** `views.py:72-75`. 16 төрлийг код, нэр, тайлбараар том жижиг үсэг ялгахгүйгээр хайна:

```python
def types(request):
    q = request.GET.get("q","").strip()[:80]
    profiles = [t for t in TYPES.values() if q.casefold() in " ".join((t["code"],t["name"],t["summary"])).casefold()]
    return page(request,"types","types",profiles=profiles,q=q)
```

**Шүүлт.** `views.py:178-186`. Журналыг огнооны хязгаараар шүүх ба буруу огноог барих:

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

Үүний дараа `Counter`-оор хамгийн олон давтагдсан мэдрэмж, дундаж, долоо хоногийн 7 нүдтэй тоймыг тооцно (`views.py:187-203`).

**Form.** `explore/forms.py:10-22`. `EntryForm` нь талбарыг шалгаж, ирээдүйн огноог хориглоно:

```python
class EntryForm(forms.Form):
    mood = forms.IntegerField(min_value=1,max_value=5,error_messages={"required":"Мэдрэмжээ сонгоорой."})
    tags = forms.MultipleChoiceField(choices=[(t,t) for t in TAGS],required=False)
    ...
    def clean_day(self):
        day = self.cleaned_data["day"]
        if day > localdate():
            raise forms.ValidationError("Ирээдүйн огноо сонгох боломжгүй.")
        return day
```

**Auth.** Django-гийн `User`, `authenticate`, `login`, `logout`-ыг ашигласан. Нэвтрэх нэр нь имэйл эсвэл утасны дугаар бөгөөд `normalize_identifier` үүнийг нэг хэлбэрт оруулна (`forms.py:39-45`):

```python
    compact = re.sub(r"[\s\-().]", "", value)
    if re.fullmatch(r"\d{8}", compact):                  # 99112233
        return "+976" + compact, "phone"
    if re.fullmatch(r"976\d{8}", compact):               # 97699112233
        return "+" + compact, "phone"
    if re.fullmatch(r"\+\d{9,15}", compact):             # +97699112233, +821012345678
        return compact, "phone"
```

`SignupForm` нь нууц үг таарч байгааг шалгаад `validate_password`-оор хүчийг нь шалгана (`forms.py:60-71`). `LoginForm` нь `authenticate()`-ийг дуудна (`forms.py:95`). Нэвтрэх шаардлагатай view-үүд `@login_required` decorator-той. Нэвтэрсний дараа анх хүссэн хуудас руу буцаахдаа `safe_next()`-ээр зөвхөн өөрийн домэйны холбоосыг зөвшөөрнө (`views.py:115-118`):

```python
def safe_next(request):
    target = request.POST.get("next") or request.GET.get("next") or ""
    ok = url_has_allowed_host_and_scheme(target, allowed_hosts={request.get_host()}, require_https=request.is_secure())
    return target if ok else ""
```

Тестийн хариултуудыг DB-д биш, session-д хадгалдаг. Нэвтэрсэн хэрэглэгчийн үр дүнг зөвхөн сүүлийн хариултын POST дээр хадгалдаг тул үр дүнгийн хуудсыг refresh хийхэд давхардахгүй (`views.py:48-54`):

```python
            if step == len(QUESTIONS):
                # Үр дүнг зөвхөн энд (сүүлийн хариултын POST) хадгална — result хуудсыг refresh хийхэд давхардахгүй
                keys = [str(i) for i in range(1, len(QUESTIONS)+1)]
                if request.user.is_authenticated and all(k in answers for k in keys):
                    code, _ = score([answers[k] for k in keys])
                    QuizResult.objects.create(user=request.user, code=code)
                return redirect("explore:result")
```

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

`explore/templates/explore/404.html:1`:

```django
{% extends 'explore/base.html' %}{% block title %}Хуудас олдсонгүй{% endblock %}
```

**Цэс.** `base.html:13`-т `nav` жагсаалтаар давталт хийж, `add` filter-ээр URL-ийн нэрийг угсарна. Идэвхтэй хуудсыг `aria-current`-ээр тэмдэглэнэ (мөрийн эхний хэсэг):

```django
<nav id="primary-nav" aria-label="Үндсэн цэс">{% for route,label in nav %}{% with target='explore:'|add:route %}<a href="{% url target %}" {% if active == route %}aria-current="page"{% endif %}>{{ label }}</a>{% endwith %}{% endfor %}
```

**include.** Зан төлөвийн карт нь `type_card.html` гэсэн дахин ашиглагдах хэсэг бөгөөд 3 хуудсанд оруулагдсан (`home.html:24`, `types.html:5`, `detail.html:7`):

```django
<div class="grid four">{% for profile in profiles %}{% include 'explore/type_card.html' %}{% empty %}
```

**static.** Хуудас бүрийн эхэнд `{% load static %}`-ийг дуудна. Зургийн замыг тогтмол бичиж (`{% static 'explore/art/2cd1a.svg' %}`) эсвэл хувьсагчаар өгч болно (`type_card.html:2`):

```django
<div class="type-art {{ profile.tone }}"><div class="medallion"><img src="{% static profile.medallion %}" alt=""><img src="{% static profile.art %}" alt=""></div>
```

**filter.** `journal.html:10-12`:

```django
<div class="between"><h3>{{ entry.get_mood_display }}</h3><time datetime="{{ entry.day|date:'Y-m-d' }}">{{ entry.day|date:"Y.m.d" }}</time></div>
{% if entry.note %}<p class="note">{{ entry.note }}</p>{% endif %}{% if entry.tags %}<p class="small">{{ entry.tags|join:" · " }}</p>{% endif %}
{% if entry.reflection %}<div class="card mint"><p class="eyebrow">AI санал</p><p>{{ entry.reflection.text|linebreaksbr }}</p></div>{% endif %}
```

| Filter | Хэрэглээ |
|---|---|
| `date` | Огноог `2026.12.11` хэлбэрээр харуулах |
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

**Grid.** Картын торууд ба 2 баганатай layout-д ашигласан (`style.css:27, 41`):

```css
.split{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);align-items:center;gap:clamp(18px,3vw,42px)}
.grid{display:grid;gap:20px}.three{grid-template-columns:repeat(3,minmax(0,1fr))}.four{grid-template-columns:repeat(4,minmax(0,1fr))}.two{grid-template-columns:repeat(2,minmax(0,1fr))}
```

Зарим тор `@media`-гүйгээр өөрөө зохицдог (`style.css:130, 136`):

```css
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}
.sign-strip{display:grid;grid-template-columns:repeat(auto-fill,minmax(98px,1fr));gap:8px}
```

Журналын долоо хоногийн тойм нь 7 тэнцүү баганатай (`style.css:92`):

```css
.week{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:8px;margin-block:14px}
```

**`clamp()`-ээр уян хэмжээ.** Гарчиг дэлгэцийн өргөнөөс хамааран жигд томорч, жижгэрнэ (`style.css:9`):

```css
h1{font-size:clamp(2rem,4.4vw,3.8rem);letter-spacing:-.035em}
```

**@media.** 3 breakpoint ба хөдөлгөөн багасгах тохиргоо (`style.css:101-104`, урт мөрүүдээс зарим дүрмийг сонгон харуулав):

```css
@media(max-width:950px){ … .four{grid-template-columns:repeat(2,minmax(0,1fr))}.mood-layout{grid-template-columns:1fr} … }
@media(max-width:720px){ … .js .menu{display:inline-flex}.js .top-inner>nav:not(.open){display:none}.split,.sidebar-grid,.footer-grid,.mood-layout>aside{grid-template-columns:1fr}.three,.two{grid-template-columns:1fr} … .mood-grid{grid-template-columns:repeat(3,minmax(0,1fr))} … }
@media(max-width:360px){.four{grid-template-columns:1fr}.button{padding-inline:12px}.field-row label{min-width:0;flex:1 1 115px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
```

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

[SCREENSHOT: Нүүр хуудас — desktop (1280px) ба гар утас (375px) зэрэгцүүлсэн]
[SCREENSHOT: Гар утсан дээр «Цэс» товч дарж нээсэн цэс]
[SCREENSHOT: /mood/ — гар утсан дээрх 3 баганатай мэдрэмжийн сонголт]

### 7.6 AI модуль

**Сонгосон шалтгаан.** Хэрэглэгч тэмдэглэлээ бичсэний дараа түүнийг сонсож, ойлгосныг илэрхийлэх богино хариу өгөх нь InnerMe-ийн «өөрийгөө сонсох» зорилготой нийцдэг. Anthropic-ийн Claude API-ийн `claude-haiku-5-5` загварыг дараах шалтгаанаар сонгосон:

- Даалгавар нь 2–3 өгүүлбэрийн богино хариу тул хамгийн хурдан, хямд Haiku загвар хангалттай. Үнэ нь 1 сая input токен $0.10, output токен $0.50.
- System prompt-оор өнгө аяс ба хязгаарыг (онош тавихгүй, эмнэлгийн зөвлөгөө өгөхгүй) тодорхой зааж өгөх боломжтой.
- Албан ёсны Python SDK (`anthropic`) нь timeout, retry, алдааны төрлүүдийг бэлэн өгдөг.

**Ажиллах урсгал.**

```mermaid
sequenceDiagram
    actor U as Хэрэглэгч
    participant V as views.reflect_view
    participant A as ai.reflect
    participant C as Claude API
    participant DB as Reflection
    U->>V: POST /journal/<pk>/reflect/ (csrf)
    V->>V: own_entries → өөрийнх биш бол 404
    V->>V: note ба tags хоосон бол алдааны мессеж
    V->>A: reflect(entry)
    A->>A: ANTHROPIC_API_KEY байхгүй бол AIUnavailable
    A->>C: messages.create (timeout 15с, max_retries 1)
    C-->>A: хариу
    A-->>V: текст (эсвэл AIUnavailable)
    V->>DB: update_or_create(entry, text)
    V-->>U: redirect /journal/ (AI санал харагдана)
```

`explore/views.py:216-230`:

```python
@login_required
@require_POST
def reflect_view(request,pk):
    # Зөвхөн өөрийн тэмдэглэлд AI санал авна; бусдынх 404
    entry=get_object_or_404(own_entries(request),pk=pk)
    if not entry.note and not entry.tags:
        messages.error(request,"AI санал авахын тулд тэмдэглэлдээ бичвэр эсвэл шошго нэмээрэй.")
        return redirect("explore:journal")
    try:
        text=reflect(entry)
    except (AIUnavailable, anthropic.APIError):
        messages.error(request,"AI одоогоор хариулсангүй, дараа дахин оролдоно уу.")
        return redirect("explore:journal")
    Reflection.objects.update_or_create(entry=entry,defaults={"text":text})
    return redirect("explore:journal")
```

**Prompt.** System prompt (`explore/ai.py:8-12`):

```python
SYSTEM_PROMPT = (
    "Чи InnerMe аппын зөөлөн, дэмжлэгтэй туслах. Хэрэглэгчийн тэмдэглэлийг уншиж, "
    "мэдрэмжийг нь 2-3 өгүүлбэрээр тусгаад нэг жижиг санал өг. Онош бүү тавь, "
    "эмнэлгийн зөвлөгөө бүү өг. Монголоор хариул."
)
```

Хэрэглэгчийн мессежид зөвхөн тухайн тэмдэглэлийн 4 талбарыг оруулдаг. Хэрэглэгчийн нэр, имэйл, утасны дугаар API руу илгээгддэггүй (`ai.py:26-32`):

```python
    tags = ", ".join(entry.tags) if entry.tags else "байхгүй"
    user_message = (
        f"Огноо: {entry.day:%Y-%m-%d}\n"
        f"Мэдрэмж: {MOOD_NAMES.get(entry.mood, entry.mood)}\n"
        f"Шошго: {tags}\n"
        f"Тэмдэглэл: {entry.note or '(бичвэргүй)'}"
    )
```

API дуудлага (`ai.py:34-42`):

```python
    client = anthropic.Anthropic(timeout=15, max_retries=1)
    response = client.messages.create(
        model=MODEL,
        max_tokens=300,
        # 300 токены хязгаарыг бодох үйлдэл (thinking) идэхгүйн тулд унтраана
        thinking={"type": "disabled"},
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_message}],
    )
```

**Алдаа боловсруулалт.** Бүх алдаа хэрэглэгчид нэг ижил ойлгомжтой мессеж болж хүрнэ, апп унахгүй, DB-д юу ч хадгалагдахгүй.

| Нөхцөл | Хаана баригдана | Үр дүн |
|---|---|---|
| `ANTHROPIC_API_KEY` тохируулагдаагүй | `ai.py:23-24` → `AIUnavailable` | API дуудахгүй, алдааны мессеж |
| Сүлжээний алдаа, 15 секундээс хэтэрсэн, 4xx/5xx | `anthropic.APIError` (SDK нэг удаа дахин оролдсоны дараа) | Алдааны мессеж |
| Загвар хариулахаас татгалзсан (`stop_reason == "refusal"`) | `ai.py:45-46` → `AIUnavailable` | Алдааны мессеж |
| Хоосон хариу | `ai.py:47-49` → `AIUnavailable` | Алдааны мессеж |
| Тэмдэглэл ба шошго хоосон | `views.py:221-223` | API дуудахгүй, тусгай мессеж |
| Өөр хэрэглэгчийн тэмдэглэл | `views.py:220` | 404 |

**Тест.** Бодит API дуудахгүйн тулд `explore.views.reflect`-ийг `unittest.mock.patch`-аар орлуулсан. Амжилттай тохиолдол, алдаа, өөр хэрэглэгчийн тэмдэглэл, нэвтрээгүй хэрэглэгч гэсэн 4 тохиолдлыг шалгасан (`explore/tests.py:166-202`).

**Хязгаарлалт.**

- **Хүлээлт:** Хүсэлт синхрон ажилладаг тул хэрэглэгч хариуг хүлээнэ. Хамгийн муу тохиолдолд 15 секундийн timeout × 2 оролдлого ≈ 30 секунд үргэлжилнэ. Vercel-ийн функцийн хугацааны хязгаараас хэтэрч болзошгүй.
- **Хариуны хэмжээ:** `max_tokens=300` тул урт хариу тасарч болно. Prompt нь 2–3 өгүүлбэр хүсдэг тул энэ хэмжээ хангалттай гэж тооцсон.
- **Түүх хадгалахгүй:** Тэмдэглэл бүр нэг л AI сэтгэгдэлтэй (`OneToOneField`). Дахин хүсэхэд өмнөх хариуг дарж бичнэ.
- **Хязгааргүй хүсэлт:** Хэрэглэгч бүрийн хүсэлтийн тоог хязгаарлаагүй тул товчийг олон дарвал API-ийн зардал нэмэгдэнэ.
- **Нууцлал:** Тэмдэглэлийн текст гуравдагч этгээдийн (Anthropic) API руу илгээгдэнэ. Хэрэглэгчид энэ тухай интерфейс дээр тусгайлан мэдэгддэггүй.
- **Мэргэжлийн туслалцаа биш:** AI-ийн хариу эмнэлгийн эсвэл сэтгэл зүйн зөвлөгөө биш. Prompt-оор хязгаарласан ч загварын хариуг 100% хянах боломжгүй.
- **Тест:** Автомат тестүүд API-г mock хийдэг. Бодит хариуны чанар ба монгол хэлний байдлыг API түлхүүртэй орчинд гараар шалгах шаардлагатай.

[SCREENSHOT: /journal/ — тэмдэглэл доорх «AI санал» товч ба гарч ирсэн AI сэтгэгдэл (card mint)]
[SCREENSHOT: API түлхүүргүй үед «AI одоогоор хариулсангүй…» алдааны мессеж]
