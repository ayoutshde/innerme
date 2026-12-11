import logging
import os

from google import genai
from google.genai import types

from .data import MOODS

logger = logging.getLogger(__name__)

# Үнэгүй түвшинд (Free Tier) байгаа, хамгийн хурдан Flash-Lite загвар
MODEL = "gemini-3.5-flash-lite"
MAX_OUTPUT_TOKENS = 300
TIMEOUT_SECONDS = 15
SYSTEM_PROMPT = (
    "Чи InnerMe аппын зөөлөн, дэмжлэгтэй туслах. Хэрэглэгчийн тэмдэглэлийг уншиж, "
    "мэдрэмжийг нь 2-3 өгүүлбэрээр тусгаад нэг жижиг санал өг. Онош бүү тавь, "
    "эмнэлгийн зөвлөгөө бүү өг. Монголоор хариул."
)
MOOD_NAMES = {value: label for value, label, _ in MOODS}


class AIUnavailable(Exception):
    """AI хариу өгөх боломжгүй үед (түлхүүр байхгүй, API алдаа, хоосон хариу)."""


class AIRateLimited(AIUnavailable):
    """Gemini API-ийн quota эсвэл хурдны хязгаар (HTTP 429) хэтэрсэн үед."""


def reflect(entry) -> str:
    """Тэмдэглэлийг Gemini-д илгээж, богино дүгнэлт ба нэг санал буцаана."""
    # Түлхүүрийг зөвхөн орчны хувьсагчаас уншина — кодонд хэзээ ч бичихгүй
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise AIUnavailable("GEMINI_API_KEY тохируулагдаагүй.")

    tags = ", ".join(entry.tags) if entry.tags else "байхгүй"
    user_message = (
        f"Огноо: {entry.day:%Y-%m-%d}\n"
        f"Мэдрэмж: {MOOD_NAMES.get(entry.mood, entry.mood)}\n"
        f"Шошго: {tags}\n"
        f"Тэмдэглэл: {entry.note or '(бичвэргүй)'}"
    )

    # SDK анхнаасаа 4 удаа дахин оролддог; вэб хүсэлтийг удаан хүлээлгэхгүйн тулд нэг удаа л дахин оролдоно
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
    except Exception as exc:  # SDK-ийн бүх алдааг (сүлжээ, timeout, 4xx/5xx) нэг дор барина
        status = getattr(exc, "status_code", None) or getattr(exc, "code", None)
        # Зөвхөн алдааны төрөл, код, мессеж; API түлхүүр ба тэмдэглэлийн текстийг log-д бичихгүй
        logger.warning("Gemini API алдаа: %s (status=%s): %s",
                       type(exc).__name__, status, str(getattr(exc, "message", "") or "")[:300])
        if status == 429:
            raise AIRateLimited("Gemini API-ийн хязгаар хэтэрлээ.") from exc
        raise AIUnavailable("Gemini API алдаа өглөө.") from exc

    # Дуусаагүй, хаагдсан эсвэл текстгүй хариуг алдаа гэж үзнэ
    text = (interaction.output_text or "").strip()
    if interaction.status != "completed" or not text:
        logger.warning("Gemini хоосон эсвэл дуусаагүй хариу буцаалаа (status=%s).", interaction.status)
        raise AIUnavailable("AI хоосон хариу буцаалаа.")
    return text
