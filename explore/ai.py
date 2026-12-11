import os

import anthropic

from .data import MOODS

MODEL = "claude-haiku-5-5"
SYSTEM_PROMPT = (
    "Чи InnerMe аппын зөөлөн, дэмжлэгтэй туслах. Хэрэглэгчийн тэмдэглэлийг уншиж, "
    "мэдрэмжийг нь 2-3 өгүүлбэрээр тусгаад нэг жижиг санал өг. Онош бүү тавь, "
    "эмнэлгийн зөвлөгөө бүү өг. Монголоор хариул."
)
MOOD_NAMES = {value: label for value, label, _ in MOODS}


class AIUnavailable(Exception):
    """AI хариу өгөх боломжгүй үед (түлхүүр байхгүй, хоосон эсвэл татгалзсан хариу)."""


def reflect(entry) -> str:
    """Тэмдэглэлийг Claude-д илгээж, богино дүгнэлт ба нэг санал буцаана."""
    # Түлхүүрийг зөвхөн орчны хувьсагчаас уншина — кодонд хэзээ ч бичихгүй
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise AIUnavailable("ANTHROPIC_API_KEY тохируулагдаагүй.")

    tags = ", ".join(entry.tags) if entry.tags else "байхгүй"
    user_message = (
        f"Огноо: {entry.day:%Y-%m-%d}\n"
        f"Мэдрэмж: {MOOD_NAMES.get(entry.mood, entry.mood)}\n"
        f"Шошго: {tags}\n"
        f"Тэмдэглэл: {entry.note or '(бичвэргүй)'}"
    )

    client = anthropic.Anthropic(timeout=15, max_retries=1)
    response = client.messages.create(
        model=MODEL,
        max_tokens=300,
        # 300 токены хязгаарыг бодох үйлдэл (thinking) идэхгүйн тулд унтраана
        thinking={"type": "disabled"},
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_message}],
    )

    # Аюулгүй байдлын шалтгаанаар татгалзсан эсвэл текстгүй хариуг алдаа гэж үзнэ
    if response.stop_reason == "refusal":
        raise AIUnavailable("AI хариулахаас татгалзлаа.")
    text = "".join(b.text for b in response.content if b.type == "text").strip()
    if not text:
        raise AIUnavailable("AI хоосон хариу буцаалаа.")
    return text
