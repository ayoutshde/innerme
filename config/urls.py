from django.contrib import admin
from django.urls import include, path
urlpatterns = [
    path("admin/", admin.site.urls),   # удирдлагын самбар
    path("", include("explore.urls")),
]
