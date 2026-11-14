"""Generate matching Spanish and English CVs from the same content and layout."""

import argparse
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
LOCALE = "es"
PAGE_WIDTH, PAGE_HEIGHT = 612, 792
BLUE = HexColor("#2453e5")
DARK = HexColor("#0f172a")
BODY = HexColor("#334155")
LEFT_X, LEFT_WIDTH = 30, 146
MAIN_X, MAIN_WIDTH = 219.6, 352.8

ENGLISH = {
    "CONTACTO": "CONTACT",
    "Portafolio": "Portfolio",
    "TECNOLOGÍAS": "TECH STACK",
    "Bases de datos": "Databases",
    "Herramientas": "Tools",
    "Herramientas de IA": "AI tools",
    "Imagen y video con IA": "AI image & video",
    "Claude Code, OpenAI Codex, Orca, ChatGPT, LLM locales, ingeniería de prompts":
        "Claude Code, OpenAI Codex, Orca, ChatGPT, local LLMs, prompt engineering",
    "IDIOMAS": "LANGUAGES",
    "Español": "Spanish",
    "Nativo": "Native",
    "Inglés": "English",
    "Nivel B2 - Certificado Oxford": "B2 level - Oxford certified",
    "HABILIDADES": "SOFT SKILLS",
    "Resolución de problemas, atención al detalle, trabajo en equipo, "
    "adaptabilidad, comunicación efectiva y aprendizaje rápido.":
        "Problem solving, attention to detail, teamwork, adaptability, "
        "effective communication and fast learning.",
    "Desarrollador Full Stack Junior": "Junior Full Stack Developer",
    "Backend - Aplicaciones web - IA aplicada": "Backend - Web applications - Applied AI",
    "PERFIL PROFESIONAL": "PROFESSIONAL PROFILE",
    "Estudiante de Ingeniería de Sistemas en séptimo semestre, enfocado en "
    "desarrollo backend y full stack. Experiencia práctica en proyectos académicos "
    "y personales con Java, Spring Boot, JHipster, Python, APIs REST y bases de "
    "datos relacionales. Utilizo Claude Code, Codex y LLM locales, y orquesto "
    "agentes de IA con Orca para apoyar el desarrollo de software y la "
    "automatización de procesos.":
        "Systems Engineering student in my seventh semester, focused on backend "
        "and full stack development. Hands-on academic and personal projects "
        "using Java, Spring Boot, JHipster, Python, REST APIs and relational "
        "databases. I use Claude Code, Codex and local LLMs, and orchestrate AI "
        "agents with Orca to support software development and process automation.",
    "EXPERIENCIA": "EXPERIENCE",
    "Auditor con IA": "AI-Assisted Auditor",
    "2026 - Actualidad": "2026 - Present",
    "Audito facturación, documentación y soportes mediante un flujo de trabajo "
    "asistido por IA que diseñé con skills personalizadas.":
        "Audit billing, documentation and supporting records using an AI-assisted "
        "workflow I designed with custom AI skills.",
    "Automaticé la organización de archivos, la extracción de datos y la "
    "verificación de registros, contrastando fuentes y reportando inconsistencias.":
        "Automated file organization, data extraction and record verification, "
        "cross-checking sources and reporting inconsistencies.",
    "PROYECTOS": "PROJECTS",
    "Seguimiento de proyectos de grado - SGPG": "Thesis Project Tracking - SGPG",
    "Aplicación web": "Web application",
    "Sistema web de seguimiento de proyectos de grado con roles de estudiante, "
    "tutor y jurado. Gestión de entregas, observaciones y evaluaciones, avance "
    "por etapas y autenticación JWT.":
        "Web application for thesis project tracking with student, supervisor "
        "and examiner roles. Manages submissions, feedback and evaluations, "
        "stage-based progress and JWT authentication.",
    "Panel de pruebas de APIs HTTP que muestra respuestas, latencia e historial "
    "persistente. Demo pública en Render y Neon con límites de uso e integración "
    "continua para pruebas, análisis de código y auditoría de dependencias.":
        "HTTP API testing dashboard showing responses, latency and persistent "
        "history. Public demo on Render and Neon with rate limits and continuous "
        "integration for tests, linting and dependency audits.",
    "Marketplace B2B que conecta productores rurales con compradores urbanos. "
    "Catálogo con filtros, pedidos y panel administrativo con roles de productor, "
    "comprador y administrador. API REST con autenticación por token, desplegada "
    "en Render y Vercel.":
        "B2B marketplace connecting rural producers with urban buyers. Filterable "
        "catalog, orders and an admin panel with producer, buyer and administrator "
        "roles. Token-authenticated REST API deployed on Render and Vercel.",
    "Proyecto de grado - En desarrollo": "Degree project - In development",
    "Proyecto de grado para RVP: aplicación web instalable para registrar y "
    "consultar traslados en ambulancia, con validación de datos, acceso por "
    "roles y sincronización sin conexión.":
        "Degree project for RVP: installable web application to record and review "
        "ambulance transfers, with data validation, role-based access and "
        "offline synchronization.",
    "FORMACIÓN ACADÉMICA": "EDUCATION",
    "Ingeniería de Sistemas": "Systems Engineering",
    "2023 - Actualidad · 7.º semestre": "2023 - Present · 7th semester",
    "Inglés - Certificado Oxford B2": "English - Oxford B2 Certificate",
    "Nivel B2": "B2 level",
    "Programa Learn English - desde octubre de 2025": "Learn English program - since October 2025",
}


def localized(text):
    return ENGLISH.get(text, text) if LOCALE == "en" else text

font_dir = Path("C:/Windows/Fonts")
if (font_dir / "segoeui.ttf").exists():
    regular, bold = font_dir / "segoeui.ttf", font_dir / "seguisb.ttf"
else:
    font_dir = Path(reportlab.__file__).parent / "fonts"
    regular, bold = font_dir / "Vera.ttf", font_dir / "VeraBd.ttf"
pdfmetrics.registerFont(TTFont("CVRegular", str(regular)))
pdfmetrics.registerFont(TTFont("CVBold", str(bold)))


def paragraph(draw, text, x, top, width, size=9, leading=12, url=None):
    markup = escape(localized(text)).replace("\n", "<br/>")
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
    draw.drawString(x, baseline, localized(title))
    return baseline - 18


def row(draw, title, baseline, annotation="", url=None):
    title, annotation = localized(title), localized(annotation)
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
    draw.drawString(LEFT_X, top, localized(label))
    return paragraph(
        draw, text, LEFT_X, top - 6, LEFT_WIDTH, 8.4, 11.4, url
    ) - 9


def main(locale="es"):
    global LOCALE
    LOCALE = locale
    output = ROOT / "public" / ("cv-esteban.pdf" if locale == "en" else "cv-esteban-es.pdf")
    english = PdfReader(ROOT / "public" / "cv-esteban.pdf")
    portrait = max(
        english.pages[0].images,
        key=lambda image: image.image.width * image.image.height,
    )
    draw = canvas.Canvas(str(output), pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    draw.setTitle("Esteban Giraldo Montenegro - " + ("CV in English" if locale == "en" else "Hoja de vida en español"))
    draw.setAuthor("Esteban Giraldo Montenegro")
    draw.setSubject(localized("Desarrollador Full Stack Junior"))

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
        ("Backend", "Java, Spring Boot, JHipster, Python, Node.js, Express.js, FastAPI, Django, Django REST Framework"),
        ("Frontend", "HTML5, CSS3, JavaScript, TypeScript, Angular, Vue.js, React, Vite, Tailwind CSS"),
        ("Bases de datos", "PostgreSQL, MySQL, SQL"),
        ("Herramientas", "Docker, Maven, Git, GitHub, GitHub Actions, VS Code"),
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
    draw.drawString(MAIN_X, 695, localized("Desarrollador Full Stack Junior"))
    draw.setFont("CVRegular", 9.1)
    draw.setFillColor(BODY)
    draw.drawString(MAIN_X, 678, localized("Backend - Aplicaciones web - IA aplicada"))
    draw.setStrokeColor(HexColor("#cbd5e1"))
    draw.line(MAIN_X, 662, MAIN_X + MAIN_WIDTH, 662)

    y = section(draw, "PERFIL PROFESIONAL", MAIN_X, 642)
    y = paragraph(
        draw,
        "Estudiante de Ingeniería de Sistemas en séptimo semestre, enfocado en "
        "desarrollo backend y full stack. Experiencia práctica en proyectos académicos "
        "y personales con Java, Spring Boot, JHipster, Python, APIs REST y bases de "
        "datos relacionales. Utilizo Claude Code, Codex y LLM locales, y orquesto "
        "agentes de IA con Orca para apoyar el desarrollo de software y la "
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
            "Seguimiento de proyectos de grado - SGPG", "Aplicación web", None,
            "Sistema web de seguimiento de proyectos de grado con roles de estudiante, "
            "tutor y jurado. Gestión de entregas, observaciones y evaluaciones, avance "
            "por etapas y autenticación JWT.",
            "Java - Spring Boot - JHipster - PostgreSQL - Angular - TypeScript - JWT",
        ),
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
        y = paragraph(draw, technologies, MAIN_X, y, MAIN_WIDTH, 8.1, 11) - 11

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

    result = PdfReader(output)
    text = result.pages[0].extract_text()
    assert len(result.pages) == 1
    assert all(
        expected in text
        for expected in (
            localized("PERFIL PROFESIONAL"), localized("EXPERIENCIA"), localized("FORMACIÓN ACADÉMICA"),
            localized("Seguimiento de proyectos de grado - SGPG"),
            "Java", "Spring Boot", "JHipster", "Registro diario de traslados", "PostgreSQL", "Orca", "ComfyUI", "Higgsfield",
        )
    )
    forbidden = "PERFIL PROFESIONAL" if locale == "en" else "PROFESSIONAL PROFILE"
    assert forbidden not in text
    print(f"Generated {output}; one page; column bottoms: {sidebar_bottom:.1f}, {main_bottom:.1f} pt")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--locale", choices=("es", "en", "both"), default="es")
    args = parser.parse_args()
    for language in (("es", "en") if args.locale == "both" else (args.locale,)):
        main(language)
