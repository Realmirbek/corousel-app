import json
from groq import Groq
from app.config import settings

client = Groq(api_key=settings.GROQ_API_KEY)

SLIDE_PROMPT = """
Ты помощник для создания каруселей Instagram.
Создай карусель из {slides_count} слайдов на языке {language}.

Исходный материал:
{source_text}

Стиль текста (пример):
{style_hint}

Верни ТОЛЬКО JSON без лишних символов:
{{
  "slides": [
    {{
      "order": 1,
      "title": "Короткий заголовок до 60 символов",
      "body": "Основной текст до 200 символов",
      "footer_cta": "Призыв к действию (или null)"
    }}
  ]
}}
"""

def generate_slides(source_text: str, slides_count: int, language: str, style_hint: str = "") -> dict:
    prompt = SLIDE_PROMPT.format(
        slides_count=slides_count,
        language=language,
        source_text=source_text[:3000],
        style_hint=style_hint[:500] if style_hint else "нейтральный деловой стиль"
    )

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=4000,
    )

    content = response.choices[0].message.content
    tokens_used = response.usage.total_tokens

    # Чистим от markdown если вдруг модель добавила
    content = content.strip()
    if content.startswith("```"):
        content = content.split("```")[1]
        if content.startswith("json"):
            content = content[4:]

    data = json.loads(content)
    return {"slides": data["slides"], "tokens_used": tokens_used}