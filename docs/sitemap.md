# InnerMe — Sitemap

Эх сурвалж: `config/urls.py` ба `explore/urls.py`. Бүх нэр `explore:` namespace-тай.

```mermaid
flowchart TD
    home["/ — Нүүр<br/>home"]

    subgraph public["Нийтийн хуудсууд"]
        quiz["/test/ — Тест<br/>quiz"]
        result["/test/result/ — Үр дүн<br/>result"]
        types["/types/ — Зан төлөв<br/>types"]
        detail["/types/&lt;code&gt;/ — Төрөл<br/>type_detail"]
        zodiac["/zodiac/ — Зурхай<br/>zodiac"]
        about["/about/ — Тухай<br/>about"]
        signup["/signup/ — Бүртгүүлэх<br/>signup"]
        login["/login/ — Нэвтрэх<br/>login"]
        logout["/logout/ — Гарах (POST)<br/>logout"]
    end

    subgraph private["Нэвтрэх шаардлагатай"]
        mood["/mood/ — Шинэ тэмдэглэл<br/>mood"]
        journal["/journal/ — Миний тэмдэглэл<br/>journal"]
        edit["/journal/&lt;pk&gt;/edit/ — Засах<br/>edit"]
        delete["/journal/&lt;pk&gt;/delete/ — Устгах<br/>delete"]
        reflect["/journal/&lt;pk&gt;/reflect/ — AI санал (POST)<br/>reflect"]
    end

    subgraph staff["Admin (is_staff)"]
        admin["/admin/ — Удирдлага<br/>admin.site.urls"]
    end

    home --> quiz & types & zodiac & mood & about
    quiz -->|20 дахь хариулт| result
    result --> detail
    types --> detail
    signup -->|амжилттай| journal
    login -->|амжилттай| journal
    logout --> home
    journal --> mood & edit & delete & reflect
    mood -->|хадгалах| journal
    edit -->|хадгалах| journal
    delete -->|устгах| journal
    reflect -->|үр дүн| journal
    private -.->|нэвтрээгүй бол ?next=| login

    classDef pub fill:#eef7f1,stroke:#5a9a74
    classDef priv fill:#f1edf9,stroke:#7a63b0
    classDef adm fill:#fbf4e4,stroke:#b08a3a
    class home,quiz,result,types,detail,zodiac,about,signup,login,logout pub
    class mood,journal,edit,delete,reflect priv
    class admin adm
```

Ногоон өнгөтэй нь нийтийн, нил ягаан өнгөтэй нь нэвтрэх шаардлагатай, шар өнгөтэй нь admin хуудас. Тасархай сум нь `@login_required` нэвтрээгүй хэрэглэгчийг `/login/?next=…` руу чиглүүлдгийг харуулна.

## URL хүснэгт

| URL | name | view | template | Нэвтрэх шаардлага |
|---|---|---|---|---|
| `/` | `home` | `views.home` | `explore/home.html` | Үгүй |
| `/test/` | `quiz` | `views.quiz` | `explore/quiz.html` | Үгүй. Нэвтэрсэн бол 20 дахь хариултын дараа `QuizResult` хадгална |
| `/test/result/` | `result` | `views.result` | `explore/result.html` | Үгүй. Хариулт дутуу бол `/test/` руу буцаана |
| `/types/` | `types` | `views.types` | `explore/types.html` | Үгүй |
| `/types/<str:code>/` | `type_detail` | `views.type_detail` | `explore/detail.html` | Үгүй. Код буруу бол 404 |
| `/zodiac/` | `zodiac` | `views.zodiac` | `explore/zodiac.html` | Үгүй |
| `/mood/` | `mood` | `views.mood` | `explore/mood.html` | Тийм |
| `/journal/` | `journal` | `views.journal` | `explore/journal.html` | Тийм |
| `/journal/<int:pk>/edit/` | `edit` | `views.mood` | `explore/mood.html` | Тийм. Өөрийнх биш бол 404 |
| `/journal/<int:pk>/delete/` | `delete` | `views.delete` | `explore/delete.html` | Тийм. Өөрийнх биш бол 404 |
| `/journal/<int:pk>/reflect/` | `reflect` | `views.reflect_view` | — (зөвхөн POST, `/journal/` руу redirect) | Тийм. Өөрийнх биш бол 404 |
| `/signup/` | `signup` | `views.signup` | `explore/signup.html` | Үгүй. Нэвтэрсэн бол `/journal/` руу |
| `/login/` | `login` | `views.login_view` | `explore/login.html` | Үгүй. Нэвтэрсэн бол `/journal/` руу |
| `/logout/` | `logout` | `views.logout_view` | — (зөвхөн POST, `/` руу redirect) | Үгүй |
| `/about/` | `about` | `views.about` | `explore/about.html` | Үгүй |
| `/admin/` | `admin:index` гэх мэт | `admin.site.urls` | Django admin-ы template-ууд | Тийм, `is_staff=True` хэрэгтэй |
| (олдоогүй URL) | — | `views.not_found` (`handler404`) | `explore/404.html` | Үгүй. Зөвхөн `DEBUG=False` үед ажиллана |
