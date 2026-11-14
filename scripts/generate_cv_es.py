"""Generate the Spanish CV; keep its content aligned with the English PDF."""

from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape

import reportlab
from pypdf import PdfReader
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "public" / "cv-esteban-es.pdf"
PAGE_WIDTH, PAGE_HEIGHT = 612, 792
BLUE = HexColor("#2453e5")
DARK = HexColor("#0f172a")
BODY = HexColor("#334155")
LEFT_X, LEFT_WIDTH = 30, 146
MAIN_X, MAIN_WIDTH = 219.6, 352.8

font_dir = Path("C:/Windows/Fonts")
if (font_dir / "segoeui.ttf").exists():
    regular, bold = font_dir / "segoeui.ttf", font_dir / "seguisb.ttf"
else:
    font_dir = Path(reportlab.__file__).parent / "fonts"
    regular, bold = font_dir / "Vera.ttf", font_dir / "VeraBd.ttf"
pdfmetrics.registerFont(TTFont("CVRegular", str(regular)))
pdfmetrics.registerFont(TTFont("CVBold", str(bold)))


def paragraph(draw, text, x, top, width, size=9, leading=12, url=None):
    markup = escape(text).replace("\n", "<br/>")
    if url:
        markup = f'<link href="{escape(url, {chr(34): "&quot;"})}">{markup}</link>'
    style = ParagraphStyle(
        "CV",
        fontName="CVRegular",
        fontSize=size,
        leading=leading,
        textColor=BODY,
        splitLongWords=True,
        spaceAfter=0,
        spaceBefore=0,
    )
    item = Paragraph(markup, style)
    _, height = item.wrap(width, PAGE_HEIGHT)
    item.drawOn(draw, x, top - height)
    return top - height


def section(draw, title, x, baseline):
    draw.setFillColor(BLUE)
    draw.setFont("CVBold", 9.7)
    draw.drawString(x, baseline, title)
    return baseline - 18


def row(draw, title, baseline, annotation="", url=None):
    size, annotation_size = 9.5, 7.8
    draw.setFillColor(DARK)
    draw.setFont("CVBold", size)
    draw.drawString(MAIN_X, baseline, title)
    title_width = pdfmetrics.stringWidth(title, "CVBold", size)
    if url:
        draw.linkURL(
            url,
            (MAIN_X, baseline - 2, MAIN_X + title_width, baseline + 10),
            relative=0,
            thickness=0,
        )
    if annotation:
        annotation_width = pdfmetrics.stringWidth(
            annotation, "CVRegular", annotation_size
        )
        assert title_width + annotation_width + 8 < MAIN_WIDTH, title
        draw.setFillColor(BODY)
        draw.setFont("CVRegular", annotation_size)
        draw.drawRightString(MAIN_X + MAIN_WIDTH, baseline, annotation)
    return baseline - 9


def bullet(draw, text, top):
    draw.setFillColor(BLUE)
    draw.circle(MAIN_X + 2, top - 6, 1.4, stroke=0, fill=1)
    return paragraph(draw, text, MAIN_X + 11, top, MAIN_WIDTH - 11) - 5


def sidebar_group(draw, label, text, top, url=None):
    draw.setFillColor(DARK)
    draw.setFont("CVBold", 8.5)
    draw.drawString(LEFT_X, top, label)
    return paragraph(
        draw, text, LEFT_X, top - 6, LEFT_WIDTH, 8.4, 11.4, url
    ) - 9


def main():
    english = PdfReader(ROOT / "public" / "cv-esteban.pdf")
    portrait = max(
        english.pages[0].images,
        key=lambda image: image.image.width * image.image.height,
    )
    draw = canvas.Canvas(str(OUTPUT), pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    draw.setTitle("Esteban Giraldo Montenegro - Hoja de vida en español")
    draw.setAuthor("Esteban Giraldo Montenegro")
    draw.setSubject("Desarrollador Full Stack Junior")

    draw.setFillColor(HexColor("#f4f7fa"))
    draw.rect(0, 0, 198, PAGE_HEIGHT, fill=1, stroke=0)
    draw.setStrokeColor(HexColor("#dbe2ea"))
    draw.setLineWidth(0.6)
    draw.line(198, 0, 198, PAGE_HEIGHT)
    draw.drawImage(ImageReader(BytesIO(portrait.data)), 30, 667, 94, 94)

    y = section(draw, "CONTACTO", LEFT_X, 648)
    for text, url in (
        ("Cali, Colombia", None),
        ("+57 312 682 2833", "tel:+573126822833"),
        ("giraldomontenegro2304@gmail.com", "mailto:giraldomontenegro2304@gmail.com"),
    ):
        y = paragraph(draw, text, LEFT_X, y, LEFT_WIDTH, 8.4, 11.4, url) - 4
    y -= 5
    for label, text, url in (
        ("Portafolio", "portafolio-nine-gilt.vercel.app", "https://portafolio-nine-gilt.vercel.app/"),
        ("GitHub", "github.com/estebanfrm", "https://github.com/estebanfrm"),
        ("LinkedIn", "linkedin.com/in/esteban-giraldo-\nfrm-6411ba372", "https://www.linkedin.com/in/esteban-giraldo-frm-6411ba372/"),
    ):
        y = sidebar_group(draw, label, text, y, url)

    y = section(draw, "TECNOLOGÍAS", LEFT_X, y - 8)
    for label, text in (
        ("Backend", "Python, Node.js, Express.js, FastAPI, Django, Django REST Framework"),
        ("Frontend", "HTML5, CSS3, JavaScript, Vue.js, React, Vite, Tailwind CSS"),
        ("Bases de datos", "PostgreSQL, MySQL, SQL"),
        ("Herramientas", "Docker, Git, GitHub, GitHub Actions, VS Code"),
        ("Herramientas de IA", "Claude Code, OpenAI Codex, Orca, ChatGPT, LLM locales, ingeniería de prompts"),
        ("Imagen y video con IA", "ComfyUI, Higgsfield"),
    ):
        y = sidebar_group(draw, label, text, y)
    y = section(draw, "IDIOMAS", LEFT_X, y - 8)
    y = sidebar_group(draw, "Español", "Nativo", y)
    y = sidebar_group(draw, "Inglés", "Nivel B2 - Certificado Oxford", y)
    y = section(draw, "HABILIDADES", LEFT_X, y - 8)
    sidebar_bottom = paragraph(
        draw,
        "Resolución de problemas, atención al detalle, trabajo en equipo, "
        "adaptabilidad, comunicación efectiva y aprendizaje rápido.",
        LEFT_X, y, LEFT_WIDTH, 8.4, 11.4,
    )
    assert sidebar_bottom > 25, f"Sidebar overflow: {sidebar_bottom}"

    draw.setFillColor(DARK)
    draw.setFont("CVBold", 24)
    draw.drawString(MAIN_X, 744, "ESTEBAN GIRALDO")
    draw.drawString(MAIN_X, 718, "MONTENEGRO")
    draw.setFont("CVBold", 11.2)
    draw.drawString(MAIN_X, 695, "Desarrollador Full Stack Junior")
    draw.setFont("CVRegular", 9.1)
    draw.setFillColor(BODY)
    draw.drawString(MAIN_X, 678, "Backend - Aplicaciones web - IA aplicada")
    draw.setStrokeColor(HexColor("#cbd5e1"))
    draw.line(MAIN_X, 662, MAIN_X + MAIN_WIDTH, 662)

    y = section(draw, "PERFIL PROFESIONAL", MAIN_X, 642)
    y = paragraph(
        draw,
        "Estudiante de Ingeniería de Sistemas en séptimo semestre, enfocado en "
        "desarrollo backend y full stack. Experiencia práctica en proyectos académicos "
        "y personales con Python, FastAPI, Express.js, JavaScript, Vue.js y bases de "
        "datos relacionales. Utilizo Claude Code, Codex y LLM locales, y orquesto "
        "agentes de IA con Orca para apoyar el desarrollo de APIs REST y la "
        "automatización de procesos.",
        MAIN_X, y, MAIN_WIDTH,
    )
    y = section(draw, "EXPERIENCIA", MAIN_X, y - 17)
    y = row(draw, "Auditor con IA", y, "2026 - Actualidad")
    y = paragraph(
        draw, "RVP Rescate Vida Propósito S.A.S. - Cali, Colombia",
        MAIN_X, y, MAIN_WIDTH, 8.8, 12,
    ) - 6
    y = bullet(
        draw,
        "Audito facturación, documentación y soportes mediante un flujo de trabajo "
        "asistido por IA que diseñé con skills personalizadas.",
        y,
    )
    y = bullet(
        draw,
        "Automaticé la organización de archivos, la extracción de datos y la "
        "verificación de registros, contrastando fuentes y reportando inconsistencias.",
        y,
    )

    y = section(draw, "PROYECTOS", MAIN_X, y - 12)
    projects = (
        (
            "API Pulse", "GitHub", "https://github.com/estebanfrm/Api-Pulse",
            "Panel de pruebas de APIs HTTP que muestra respuestas, latencia e historial "
            "persistente. Demo pública en Render y Neon con límites de uso e integración "
            "continua para pruebas, análisis de código y auditoría de dependencias.",
            "Vue 3 - Vite - FastAPI - PostgreSQL - SQLAlchemy - Docker - GitHub Actions",
        ),
        (
            "Agrotech Campo-Ciudad", "GitHub", "https://github.com/estebanfrm/agrotech-campo-ciudad",
            "Marketplace B2B que conecta productores rurales con compradores urbanos. "
            "Catálogo con filtros, pedidos y panel administrativo con roles de productor, "
            "comprador y administrador. API REST con autenticación por token, desplegada "
            "en Render y Vercel.",
            "Django - Django REST Framework - React - Vite - Tailwind CSS - PostgreSQL",
        ),
        (
            "Registro diario de traslados - RVP", "Proyecto de grado - En desarrollo",
            "https://github.com/estebanfrm/rvp-registro-traslados",
            "Proyecto de grado para RVP: aplicación web instalable para registrar y "
            "consultar traslados en ambulancia, con validación de datos, acceso por "
            "roles y sincronización sin conexión.",
            "PostgreSQL - FastAPI - Vue 3 - TypeScript - SQLAlchemy - Alembic - Docker",
        ),
    )
    for title, annotation, url, description, technologies in projects:
        y = row(draw, title, y, annotation, url)
        y = paragraph(draw, description, MAIN_X, y, MAIN_WIDTH) - 5
        y = paragraph(draw, technologies, MAIN_X, y, MAIN_WIDTH, 8.1, 11) - 14

    y = section(draw, "FORMACIÓN ACADÉMICA", MAIN_X, y - 1)
    y = row(draw, "Ingeniería de Sistemas", y, "2023 - Actualidad · 7.º semestre")
    y = paragraph(
        draw, "Fundación Universitaria Católica Lumen Gentium - Cali",
        MAIN_X, y, MAIN_WIDTH,
    ) - 14
    y = row(draw, "Inglés - Certificado Oxford B2", y, "Nivel B2")
    main_bottom = paragraph(
        draw, "Programa Learn English - desde octubre de 2025",
        MAIN_X, y, MAIN_WIDTH,
    )
    assert main_bottom > 25, f"Main column overflow: {main_bottom}"
    draw.save()

    result = PdfReader(OUTPUT)
    text = result.pages[0].extract_text()
    assert len(result.pages) == 1
    assert all(
        expected in text
        for expected in (
            "PERFIL PROFESIONAL", "EXPERIENCIA", "FORMACIÓN ACADÉMICA",
            "Registro diario de traslados", "PostgreSQL", "Orca", "ComfyUI", "Higgsfield",
        )
    )
    assert "PROFESSIONAL PROFILE" not in text and "Degree project" not in text
    print(f"Generated {OUTPUT}; one page; column bottoms: {sidebar_bottom:.1f}, {main_bottom:.1f} pt")


if __name__ == "__main__":
    main()
