import os
import uuid
import zipfile
import tempfile
import textwrap
from PIL import Image, ImageDraw, ImageFont
from app.models.carousel import Carousel
from app.models.slide import Slide
from app.services.storage import upload_file

SLIDE_WIDTH = 1080
SLIDE_HEIGHT = 1350

TEMPLATES = {
    "classic": {
        "bg": "#FFFFFF",
        "title_color": "#1A1A1A",
        "body_color": "#444444",
        "accent": "#6C47FF",
        "num_color": "#CCCCCC",
    },
    "bold": {
        "bg": "#0F0F0F",
        "title_color": "#FFFFFF",
        "body_color": "#CCCCCC",
        "accent": "#6C47FF",
        "num_color": "#444444",
    },
    "minimal": {
        "bg": "#F7F7F7",
        "title_color": "#222222",
        "body_color": "#555555",
        "accent": "#22C55E",
        "num_color": "#DDDDDD",
    },
}

def hex_to_rgb(hex_color: str):
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def get_font(size: int, bold: bool = False):
    font_paths = [
        f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'- Bold' if bold else ''}.ttf",
        f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if bold else ''}.ttf",
    ]
    for path in font_paths:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except:
                pass
    return ImageFont.load_default()

def draw_text_wrapped(draw, text, x, y, max_width, font, color, line_height=1.4):
    if not text:
        return y
    
    # Разбиваем текст на строки по ширине
    words = text.split()
    lines = []
    current_line = []
    
    for word in words:
        test_line = " ".join(current_line + [word])
        bbox = draw.textbbox((0, 0), test_line, font=font)
        w = bbox[2] - bbox[0]
        if w <= max_width:
            current_line.append(word)
        else:
            if current_line:
                lines.append(" ".join(current_line))
            current_line = [word]
    
    if current_line:
        lines.append(" ".join(current_line))
    
    font_size = font.size if hasattr(font, 'size') else 40
    line_h = int(font_size * line_height)
    
    for line in lines:
        draw.text((x, y), line, font=font, fill=color)
        y += line_h
    
    return y

def render_slide(slide: Slide, carousel: Carousel, total: int) -> Image.Image:
    template = TEMPLATES.get(carousel.template, TEMPLATES["classic"])
    bg_color = carousel.bg_color if carousel.bg_color and carousel.bg_color != "#ffffff" else template["bg"]
    
    try:
        bg_rgb = hex_to_rgb(bg_color)
    except:
        bg_rgb = hex_to_rgb(template["bg"])
    
    img = Image.new("RGB", (SLIDE_WIDTH, SLIDE_HEIGHT), bg_rgb)
    
    # Если есть фото фона — загружаем
    if carousel.bg_image_url:
        try:
            import httpx
            response = httpx.get(carousel.bg_image_url.replace("localhost", "minio"), timeout=5)
            from io import BytesIO
            bg_img = Image.open(BytesIO(response.content)).convert("RGB")
            bg_img = bg_img.resize((SLIDE_WIDTH, SLIDE_HEIGHT))
            img.paste(bg_img)
            
            # Затемнение
            if carousel.bg_dim and carousel.bg_dim > 0:
                overlay = Image.new("RGBA", (SLIDE_WIDTH, SLIDE_HEIGHT), (0, 0, 0, int(255 * carousel.bg_dim)))
                img = img.convert("RGBA")
                img = Image.alpha_composite(img, overlay).convert("RGB")
        except Exception as e:
            print(f"BG image error: {e}")
    
    draw = ImageDraw.Draw(img)
    
    
    pad = carousel.padding or 80
    content_width = SLIDE_WIDTH - (pad * 2)
    
    # Шрифты
    font_title = get_font(72, bold=True)
    font_body = get_font(46)
    font_small = get_font(38)
    font_num = get_font(120, bold=True)
    font_cta = get_font(42, bold=True)
    
    title_color = hex_to_rgb(template["title_color"])
    body_color = hex_to_rgb(template["body_color"])
    accent_color = hex_to_rgb(template["accent"])
    num_color = hex_to_rgb(template["num_color"])
    
    # Большой номер слайда (декоративный фон)
    num_text = str(slide.order)
    draw.text((SLIDE_WIDTH - pad - 20, 40), num_text, font=font_num, fill=num_color, anchor="rt")
    
    # Шапка
    if carousel.show_header and carousel.header_text:
        draw.text((pad, 60), carousel.header_text, font=font_small, fill=body_color)
        # Линия под шапкой
        draw.rectangle([pad, 110, SLIDE_WIDTH - pad, 113], fill=accent_color)
    
    # Акцентная линия слева
    draw.rectangle([pad - 20, SLIDE_HEIGHT // 3 - 20, pad - 8, SLIDE_HEIGHT // 3 + 100], fill=accent_color)
    
    # Заголовок
    y = SLIDE_HEIGHT // 3
    if slide.title:
        y = draw_text_wrapped(draw, slide.title, pad, y, content_width, font_title, title_color, 1.2)
        y += 40
    
    # Разделитель
    draw.rectangle([pad, y, pad + 60, y + 4], fill=accent_color)
    y += 40
    
    # Тело текста
    if slide.body:
        y = draw_text_wrapped(draw, slide.body, pad, y, content_width, font_body, body_color, 1.5)
        y += 30
    
    # CTA
    if slide.footer_cta:
        draw.text((pad, y), slide.footer_cta, font=font_cta, fill=accent_color)
    
    # Подвал
    if carousel.show_footer and carousel.footer_text:
        footer_y = SLIDE_HEIGHT - pad - 50
        draw.rectangle([pad, footer_y - 20, SLIDE_WIDTH - pad, footer_y - 17], fill=num_color)
        draw.text((pad, footer_y), carousel.footer_text, font=font_small, fill=body_color)
    
    # Прогресс бар внизу
    progress = slide.order / total
    bar_h = 8
    draw.rectangle([0, SLIDE_HEIGHT - bar_h, SLIDE_WIDTH, SLIDE_HEIGHT], fill=num_color)
    draw.rectangle([0, SLIDE_HEIGHT - bar_h, int(SLIDE_WIDTH * progress), SLIDE_HEIGHT], fill=accent_color)
    
    return img

def export_carousel(carousel: Carousel, slides: list[Slide]) -> str:
    with tempfile.TemporaryDirectory() as tmpdir:
        zip_path = os.path.join(tmpdir, "slides.zip")
        total = len(slides)

        with zipfile.ZipFile(zip_path, "w") as zf:
            for slide in slides:
                img = render_slide(slide, carousel, total)
                slide_path = os.path.join(tmpdir, f"slide_{slide.order:02d}.png")
                img.save(slide_path, "PNG", quality=95)
                zf.write(slide_path, f"slide_{slide.order:02d}.png")

        object_name = f"exports/{carousel.id}/{uuid.uuid4()}.zip"
        url = upload_file(zip_path, object_name, "application/zip")
        return url