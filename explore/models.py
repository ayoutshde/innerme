from django.conf import settings
from django.db import models
from .data import MOODS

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


class QuizResult(models.Model):
    # Нэвтэрсэн хэрэглэгчийн дуусгасан тест бүрийн үр дүн (зан төлөвийн 4 үсэгт код)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="results")
    code = models.CharField(max_length=4)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return f"{self.user} · {self.code} · {self.created:%Y-%m-%d %H:%M}"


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
