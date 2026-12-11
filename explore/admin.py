from django.contrib import admin
from .models import Entry, QuizResult, Reflection


@admin.register(Entry)
class EntryAdmin(admin.ModelAdmin):
    # Тэмдэглэлийг өдөр, мэдрэмж, хэрэглэгчээр нь харах ба шүүх
    list_display = ("day", "user", "mood", "note", "created")
    list_filter = ("mood", "day")
    search_fields = ("note", "user__username")


@admin.register(QuizResult)
class QuizResultAdmin(admin.ModelAdmin):
    # Тестийн үр дүнг кодоор нь шүүх
    list_display = ("user", "code", "created")
    list_filter = ("code", "created")
    search_fields = ("code", "user__username")


@admin.register(Reflection)
class ReflectionAdmin(admin.ModelAdmin):
    # Эргэцүүлэл болон түүний харгалзах тэмдэглэл
    list_display = ("entry", "text", "created", "updated")
    list_filter = ("created", "updated")
    search_fields = ("text", "entry__note", "entry__user__username")
