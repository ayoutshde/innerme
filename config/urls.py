from django.contrib import admin
from django.urls import include, path
urlpatterns = [
    path("admin/", admin.site.urls),   # удирдлагын самбар
    path("", include("explore.urls")),
]
# DEBUG=False үед олдоогүй хуудсанд өөрийн 404 хуудсыг харуулна
handler404 = "explore.views.not_found"
