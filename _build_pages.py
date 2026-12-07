# -*- coding: utf-8 -*-
"""Genera las páginas estáticas del portal DGME. No forma parte del sitio publicado."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent

ICONS = {
    "home": '<path d="M4 10.6 12 4l8 6.6"/><path d="M6 10.2V20h12v-9.8"/><path d="M10 20v-5h4v5"/>',
    "building": '<path d="M4 20h16"/><path d="M6 20V5.5A1.5 1.5 0 0 1 7.5 4h9A1.5 1.5 0 0 1 18 5.5V20"/><path d="M9 8h.01M12 8h.01M15 8h.01M9 12h.01M12 12h.01M15 12h.01M10 20v-3h4v3"/>',
    "monitor": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
    "files": '<path d="M8 4h7l4 4v12a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1Z"/><path d="M15 4v4h4"/><path d="M5 8H4a1 1 0 0 0-1 1v11a1 1 0 0 0 1 1h11"/>',
    "clipboard": '<rect x="6" y="4" width="12" height="16" rx="2"/><path d="M9 4.5h6V6a1 1 0 0 1-1 1h-4a1 1 0 0 1-1-1V4.5Z"/><path d="M9 11h6M9 15h4"/>',
    "package": '<path d="M3 8.2 12 4l9 4.2v7.6L12 20 3 15.8V8.2Z"/><path d="M12 20V11.2"/><path d="M3 8.2 12 12.4 21 8.2"/>',
    "printer": '<path d="M7 8V4h10v4"/><path d="M6 17H5a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-1"/><rect x="7" y="14" width="10" height="6" rx="1"/>',
    "audit": '<path d="M4 19V6a2 2 0 0 1 2-2h7l5 5v10a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2Z"/><path d="M13 4v5h5"/><path d="M8 13h5M8 16h3"/>',
    "scale": '<path d="M12 4v16"/><path d="M8 20h8"/><path d="M12 6h7l-2.2 5.2a3.2 3.2 0 0 1-6.1 0L12 6Z"/><path d="M12 6H5l2.2 5.2a3.2 3.2 0 0 0 6.1 0L12 6Z"/>',
    "chart": '<path d="M4 19h16"/><path d="M7 16v-4"/><path d="M12 16V8"/><path d="M17 16v-7"/>',
    "users": '<path d="M16 20v-1.2A3.8 3.8 0 0 0 12.2 15H7.8A3.8 3.8 0 0 0 4 18.8V20"/><circle cx="10" cy="8" r="3"/><path d="M20 20v-1.1A3.4 3.4 0 0 0 17.2 15.6"/><path d="M16 5.2a3 3 0 0 1 0 5.6"/>',
    "landmark": '<path d="M4 10h16"/><path d="M6 10v8M10 10v8M14 10v8M18 10v8"/><path d="M3 18h18"/><path d="M12 3 4 8h16L12 3Z"/>',
    "access": '<circle cx="12" cy="5" r="2"/><path d="M8 21v-2.2a4 4 0 0 1 4-4 4 4 0 0 1 4 4V21"/><path d="M5 13h4M15 13h4M7 13v3M17 13v3"/>',
    "shield": '<path d="M12 3 5 6v6.2c0 4 2.8 6.7 7 8.8 4.2-2.1 7-4.8 7-8.8V6l-7-3Z"/><path d="M9 12.2 11 14l4-4.2"/>',
    "house": '<path d="M4 11.2 12 4l8 7.2"/><path d="M6 10.4V20h12v-9.6"/><path d="M10 20v-5h4v5"/>',
    "sport": '<circle cx="12" cy="12" r="8"/><path d="M12 4c2.2 2.4 3.3 5 3.3 8S14.2 17.6 12 20c-2.2-2.4-3.3-5-3.3-8S9.8 6.4 12 4Z"/><path d="M4.8 9h14.4M4.8 15h14.4"/>',
    "palette": '<path d="M12 4a8 8 0 1 0 0 16h1.2a2 2 0 0 0 0-4H12a2 2 0 0 1 0-4 8 8 0 0 0 0-8Z"/><circle cx="8" cy="10" r="0.8" fill="currentColor" stroke="none"/><circle cx="10" cy="7.2" r="0.8" fill="currentColor" stroke="none"/><circle cx="14" cy="7.4" r="0.8" fill="currentColor" stroke="none"/>',
    "book": '<path d="M5 5.5A2.5 2.5 0 0 1 7.5 3H20v16H7.5A2.5 2.5 0 0 0 5 21.5V5.5Z"/><path d="M5 18.5A2.5 2.5 0 0 1 7.5 16H20"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 12 9 5 9-5"/><path d="m3 16 9 5 9-5"/>',
    "download": '<path d="M12 4v10"/><path d="m8 10 4 4 4-4"/><path d="M5 19h14"/>',
    "arrow": '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
    "phone": '<path d="M8 3h3l1.5 4-2 1.5a12 12 0 0 0 5 5L17 12l4 1.5V17a2 2 0 0 1-2 2A15 15 0 0 1 5 6a2 2 0 0 1 2-2Z"/>',
    "pin": '<path d="M12 21s7-6.1 7-11a7 7 0 1 0-14 0c0 4.9 7 11 7 11Z"/><circle cx="12" cy="10" r="2.2"/>',
}


def svg(name):
    return (
        '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" '
        'stroke="currentColor" stroke-width="1.7" stroke-linecap="round" '
        'stroke-linejoin="round">%s</svg>' % ICONS[name]
    )


def asset(depth, path):
    return ("../" * depth) + path


def href(depth, dest):
    if depth == 0:
        return dest
    if dest.startswith("pages/"):
        return dest.split("/", 1)[1]
    return "../" + dest


GERENCIA = [
    ("infotecnologia", "Infotecnología", "pages/infotecnologia.html", "monitor"),
    ("bienes-nacionales", "Bienes Nacionales", "pages/bienes-nacionales.html", "files"),
    ("recursos-materiales", "Recursos Materiales", "pages/recursos-materiales.html", "clipboard"),
    ("almacen", "Almacén", "pages/almacen.html", "package"),
    ("imprenta", "Imprenta", "pages/imprenta.html", "printer"),
]

PRIMARY = [
    ("inicio", "DGME", "index.html", "home"),
    ("auditoria", "Auditoría", "pages/auditoria.html", "audit"),
    ("legal", "Legal", "pages/legal.html", "scale"),
    ("estadisticas", "Estadísticas", "pages/estadisticas.html", "chart"),
]


def nav(depth, page):
    gerencia_ids = {item[0] for item in GERENCIA}
    open_class = " is-open" if page in gerencia_ids else ""
    expanded = "true" if page in gerencia_ids else "false"

    def link(pid, label, dest, icon, sub=False):
        cls = "nav-sublink" if sub else "nav-link"
        active = " is-active" if pid == page else ""
        current = ' aria-current="page"' if pid == page else ""
        return (
            '<a class="%s%s" data-nav="%s" href="%s"%s>%s<span>%s</span></a>'
            % (cls, active, pid, href(depth, dest), current, svg(icon), label)
        )

    items = ['<ul class="nav-list">', "<li>%s</li>" % link(*PRIMARY[0])]
    items.append(
        """<li>
          <div class="nav-accordion%s" data-accordion>
            <button class="nav-accordion__trigger" type="button" data-accordion-trigger aria-expanded="%s" aria-controls="menu-gerencia">
              %s<span>Gerencia</span>%s
            </button>
            <div class="nav-accordion__panel" id="menu-gerencia">
              <div class="nav-accordion__inner">
                <ul class="nav-sublist">
                  %s
                </ul>
              </div>
            </div>
          </div>
        </li>"""
        % (
            open_class,
            expanded,
            svg("building"),
            svg("arrow").replace("<svg ", '<svg class="chevron" ').replace(
                ICONS["arrow"],
                '<path d="m6 9 6 6 6-6"/>',
            ),
            "\n".join("<li>%s</li>" % link(*item, True) for item in GERENCIA),
        )
    )
    for item in PRIMARY[1:]:
        items.append("<li>%s</li>" % link(*item))
    items.append("</ul>")
    return "\n".join(items)


def chrome(depth, page, title, description, main, module):
    root = asset(depth, "")
    return """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="%s">
  <meta name="theme-color" content="#12304A">
  <title>%s</title>
  <link rel="icon" href="%simages/Imagen1.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@500;600&amp;family=Outfit:wght@300;400;500;600;700&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="%scss/style.css">
</head>
<body data-page="%s" data-future-module="%s">
  <!--
    Portal DGME, etapa 1. Sitio estático para GitHub Pages.
    La marca data-future-module reserva el punto de montaje del LMS,
    de los roles y de los módulos administrativos.
  -->
  <a class="skip-link" href="#contenido">Saltar al contenido</a>
  <div class="app-shell">
    <aside class="sidebar" id="barra-lateral" data-sidebar aria-label="Navegación institucional">
      <div class="sidebar__brand">
        <span class="sidebar__mark">ME</span>
        <div>
          <strong>DGME</strong>
          <small>Portal institucional</small>
        </div>
      </div>
      %s
      <p class="sidebar__note">Secretaría de Educación de Honduras</p>
    </aside>
    <button class="nav-backdrop" type="button" data-nav-backdrop hidden aria-label="Cerrar menú"></button>
    <div class="workspace">
      <header class="masthead">
        <button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="barra-lateral" aria-label="Abrir menú">
          <span></span>
          <span></span>
          <span></span>
        </button>
        <img class="masthead__logo" src="%simages/Imagen1.png" alt="Escudo de la Secretaría de Educación de Honduras">
        <div class="wordmark">
          <span class="wordmark__line">Dirección General de</span>
          <span class="wordmark__accent">Modalidades Educativas</span>
        </div>
      </header>
      <main class="page" id="contenido">
        %s
      </main>
      <footer class="site-footer">
        <div class="site-footer__inner">
          <div>
            <strong>Dirección General de Modalidades Educativas</strong>
            <span class="site-footer__org">Secretaría de Educación de Honduras</span>
          </div>
          <ul class="contact-list">
            <li>%s<span>Correo institucional</span></li>
            <li>%s<span>Teléfono</span></li>
            <li>%s<span>Ubicación</span></li>
          </ul>
          <p class="site-footer__copy">© 2027 Todos los derechos reservados.</p>
        </div>
      </footer>
    </div>
  </div>
  <script src="%sjs/app.js"></script>
</body>
</html>
""" % (
        description,
        title,
        root,
        root,
        page,
        module,
        nav(depth, page),
        root,
        main,
        svg("mail"),
        svg("phone"),
        svg("pin"),
        root,
    )


CARDS = [
    (
        "01",
        "users",
        "Subdirección General de Educación para Jóvenes y Adultos",
        "Educación básica flexible, del 1.º al 9.º grado.",
        "pages/jovenes-adultos.html",
    ),
    (
        "02",
        "landmark",
        "Subdirección General para Pueblos Indígenas y Afrohondureños",
        "Atención educativa con pertinencia cultural.",
        "pages/pueblos-indigenas.html",
    ),
    (
        "03",
        "access",
        "Subdirección de Educación para Personas con Capacidades Diferentes y Talentos Excepcionales",
        "Inclusión educativa y desarrollo del talento.",
        "pages/capacidades-diferentes.html",
    ),
    (
        "04",
        "shield",
        "Subdirección General de Educación para Prevención y Rehabilitación Social",
        "Educación para la prevención y la reinserción.",
        "pages/rehabilitacion-social.html",
    ),
    (
        "05",
        "house",
        "Subdirección General de Educación en Casa",
        "Acompañamiento educativo en el hogar.",
        "pages/educacion-casa.html",
    ),
    (
        "06",
        "sport",
        "Subdirección General de Educación Física y Deportes",
        "Movimiento, salud y práctica deportiva.",
        "pages/educacion-fisica.html",
    ),
    (
        "07",
        "palette",
        "Subdirección General de Educación Artística",
        "Expresión, cultura y creación.",
        "pages/educacion-artistica.html",
    ),
]


def index_main():
    cards = []
    for number, icon, title, text, dest in CARDS:
        cards.append(
            """<a class="modality-card reveal" href="%s">
            <span class="modality-card__top">
              <span class="modality-card__index">%s</span>
              <span class="modality-card__icon">%s</span>
            </span>
            <h2>%s</h2>
            <p>%s</p>
            <span class="modality-card__cta">Conocer más %s</span>
          </a>"""
            % (dest, number, svg(icon), title, text, svg("arrow"))
        )
    return """
        <section class="hero">
          <div>
            <p class="eyebrow">Secretaría de Educación de Honduras</p>
            <h1>Plataforma Educativa de la Dirección General de Modalidades Educativas</h1>
            <p class="lede">Acceso a recursos educativos y modalidades de aprendizaje para jóvenes y adultos.</p>
            <a class="btn btn--primary" href="#subdirecciones">Explorar Recursos %s</a>
          </div>
          <div class="hero__visual">
            <span class="hero__glow" aria-hidden="true"></span>
            <span class="hero__shadow" aria-hidden="true"></span>
            <img class="hero__book" src="images/libro_Transparente.png" alt="Libro de texto de primer grado de la Dirección General de Modalidades Educativas">
          </div>
        </section>
        <section id="subdirecciones" aria-labelledby="titulo-subdirecciones">
          <div class="section-heading">
            <p class="eyebrow">Modalidades</p>
            <h2 id="titulo-subdirecciones">Subdirecciones</h2>
            <p>Cada espacio reúne la información y, en la siguiente etapa, los materiales de su modalidad.</p>
          </div>
          <div class="modality-grid">
            %s
          </div>
        </section>
    """ % (svg("arrow"), "\n".join(cards))


def jovenes_main():
    grades = []
    for grade in range(1, 10):
        grades.append(
            """<article class="grade-card" data-grade="%d" data-module="biblioteca">
              <span>Grado</span>
              <strong>%d.º</strong>
              <em>Material en preparación</em>
            </article>"""
            % (grade, grade)
        )
    futures = [
        ("users", "Estudiantes", "Acceso futuro al aula y a los materiales de su grado."),
        ("book", "Docentes", "Espacio previsto para guiar contenidos y seguimiento."),
        ("building", "Administradores", "Gestión institucional de usuarios, sedes y recursos."),
        ("layers", "Biblioteca digital", "Repositorio de textos descargables del 1.º al 9.º grado."),
    ]
    future_html = "\n".join(
        """<article class="future-card">
              <span>Próxima etapa</span>
              <h3>%s</h3>
              <p>%s</p>
            </article>"""
        % (title, text)
        for _, title, text in futures
    )
    pillars = [
        ("book", "Modalidad flexible", "Organización del aprendizaje acorde al ritmo y al contexto de cada persona."),
        ("layers", "Del 1.º al 9.º grado", "La estructura ya distingue cada grado para recibir sus contenidos."),
        ("download", "Materiales educativos", "La descarga quedará disponible al integrar la biblioteca digital."),
    ]
    pillar_html = "\n".join(
        """<article class="glass-card">
            <span class="icon-badge">%s</span>
            <h3>%s</h3>
            <p>%s</p>
          </article>"""
        % (svg(icon), title, text)
        for icon, title, text in pillars
    )
    return """
        <!-- Base del LMS de Jóvenes y Adultos. Los grados usan data-grade para enlazar el repositorio. -->
        <section class="page-intro">
          <div>
            <p class="eyebrow">Subdirección General</p>
            <h1>Educación para Jóvenes y Adultos</h1>
            <p class="lede">Modalidades de aprendizaje para que jóvenes y personas adultas cursen la educación básica, del primer al noveno grado.</p>
          </div>
          <div class="hero__visual">
            <span class="hero__glow" aria-hidden="true"></span>
            <span class="hero__shadow" aria-hidden="true"></span>
            <img class="hero__book" src="../images/libro_Transparente.png" alt="Texto educativo de la modalidad de jóvenes y adultos">
          </div>
        </section>
        <section class="band" aria-labelledby="ejes">
          <h2 class="block-title" id="ejes">Cómo se organiza esta modalidad</h2>
          <div class="pillar-grid">
            %s
          </div>
        </section>
        <section class="band" aria-labelledby="grados">
          <div class="section-heading">
            <p class="eyebrow">Biblioteca por grado</p>
            <h2 class="block-title" id="grados">Recursos educativos</h2>
            <p>Los materiales de cada grado se publicarán aquí para su consulta y descarga.</p>
          </div>
          <div class="grade-grid">
            %s
          </div>
        </section>
        <section class="future-panel" aria-labelledby="lms">
          <div class="section-heading">
            <p class="eyebrow">Evolución del portal</p>
            <h2 class="block-title" id="lms">Hacia el aula virtual</h2>
            <p class="muted">Esta vista queda lista para sumar usuarios, roles y la biblioteca digital sin rehacer la navegación.</p>
          </div>
          <div class="future-grid">
            %s
          </div>
        </section>
    """ % (pillar_html, "\n".join(grades), future_html)


def construction_main(depth, eyebrow, note=""):
    image = asset(depth, "images/construccion.png")
    home = href(depth, "index.html")
    return """
        %s
        <section class="construction">
          <p class="eyebrow">%s</p>
          <img src="%s" alt="Ilustración de una sección en construcción">
          <h1>SITIO EN CONSTRUCCIÓN</h1>
          <p>Estamos recopilando y organizando la información necesaria para esta sección.</p>
          <p>Dirección General de Modalidades Educativas.</p>
          <a class="btn btn--primary" href="%s">Volver al inicio</a>
        </section>
    """ % (note, eyebrow, image, home)


ALMACEN_NOTE = """<!--
          Módulo futuro de Almacén.
          Funciones previstas: inventario de textos educativos, control de entradas
          y salidas, distribución a centros educativos, reportes y estadísticas.
          Contrato preliminar: window.DGME.modulos.almacen en js/app.js.
          Persistencia prevista: PostgreSQL, a través de una API Node.js.
        -->"""

CONSTRUCTION = [
    ("pueblos-indigenas", "Subdirección General para Pueblos Indígenas y Afrohondureños", "portal", ""),
    ("capacidades-diferentes", "Subdirección de Educación para Personas con Capacidades Diferentes y Talentos Excepcionales", "portal", ""),
    ("rehabilitacion-social", "Subdirección General de Educación para Prevención y Rehabilitación Social", "portal", ""),
    ("educacion-casa", "Subdirección General de Educación en Casa", "portal", ""),
    ("educacion-fisica", "Subdirección General de Educación Física y Deportes", "portal", ""),
    ("educacion-artistica", "Subdirección General de Educación Artística", "portal", ""),
    ("infotecnologia", "Infotecnología", "administracion", ""),
    ("bienes-nacionales", "Bienes Nacionales", "administracion", ""),
    ("recursos-materiales", "Recursos Materiales", "administracion", ""),
    ("almacen", "Almacén", "almacen", ALMACEN_NOTE),
    ("imprenta", "Imprenta", "administracion", ""),
    ("auditoria", "Auditoría", "administracion", ""),
    ("legal", "Legal", "administracion", ""),
    ("estadisticas", "Estadísticas", "estadisticas", ""),
    ("sitio-construccion", "Sección institucional", "portal", ""),
]


def draw_construction():
    size = 1200
    image = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((180, 150, 1040, 1020), fill=(133, 206, 209, 90))
    glow = glow.filter(ImageFilter.GaussianBlur(36))
    image.alpha_composite(glow)
    draw = ImageDraw.Draw(image)
    navy = (18, 48, 74, 255)
    teal = (133, 206, 209, 255)
    ice = (244, 248, 250, 255)
    white = (255, 255, 255, 255)
    deep = (23, 78, 104, 255)

    draw.rounded_rectangle((250, 860, 950, 930), radius=36, fill=(18, 48, 74, 28))
    draw.rounded_rectangle((310, 560, 620, 840), radius=36, fill=navy)
    draw.rounded_rectangle((430, 390, 760, 690), radius=36, fill=deep)
    draw.rounded_rectangle((560, 230, 910, 540), radius=40, fill=teal)

    def windows(box_color, coords):
        for x, y, w, h in coords:
            draw.rounded_rectangle((x, y, x + w, y + h), radius=8, fill=box_color)

    windows(ice, [(370, 630, 70, 58), (470, 630, 70, 58), (370, 730, 70, 58), (470, 730, 70, 58)])
    windows(ice, [(490, 460, 70, 54), (590, 460, 70, 54), (490, 550, 70, 54)])
    windows((18, 48, 74, 55), [(630, 300, 78, 58), (740, 300, 78, 58), (630, 400, 78, 58), (740, 400, 78, 58)])

    draw.rounded_rectangle((188, 250, 214, 860), radius=12, fill=navy)
    draw.polygon([(200, 268), (690, 150), (690, 182), (214, 292)], fill=navy)
    draw.line((560, 176, 560, 280), fill=teal, width=8)
    draw.arc((528, 268, 592, 332), 20, 250, fill=teal, width=8)
    draw.rounded_rectangle((250, 690, 390, 860), radius=22, fill=white)
    draw.rectangle((312, 690, 326, 860), fill=teal)
    draw.rounded_rectangle((278, 740, 304, 756), radius=4, fill=(133, 206, 209, 180))
    draw.rounded_rectangle((334, 740, 368, 756), radius=4, fill=(18, 48, 74, 40))
    draw.rounded_rectangle((278, 776, 304, 792), radius=4, fill=(18, 48, 74, 28))
    draw.rounded_rectangle((334, 776, 368, 792), radius=4, fill=(133, 206, 209, 180))

    out = ROOT / "images" / "construccion.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    image.save(out)


def main():
    images = ROOT / "images"
    images.mkdir(exist_ok=True)
    (ROOT / "pages").mkdir(exist_ok=True)
    (ROOT / "assets").mkdir(exist_ok=True)
    (ROOT / "assets" / ".gitkeep").write_text("", encoding="utf-8")
    source = ROOT / "img"
    for name in ("Imagen1.png", "libro_Transparente.png"):
        target = images / name
        target.write_bytes((source / name).read_bytes())
    draw_construction()

    index = chrome(
        0,
        "inicio",
        "DGME | Dirección General de Modalidades Educativas",
        "Portal institucional de la Dirección General de Modalidades Educativas, Secretaría de Educación de Honduras.",
        index_main(),
        "portal",
    )
    (ROOT / "index.html").write_text(index, encoding="utf-8")

    jovenes = chrome(
        1,
        "jovenes-adultos",
        "Jóvenes y Adultos | DGME",
        "Subdirección General de Educación para Jóvenes y Adultos. Recursos del 1.º al 9.º grado.",
        jovenes_main(),
        "lms",
    )
    (ROOT / "pages" / "jovenes-adultos.html").write_text(jovenes, encoding="utf-8")

    for slug, eyebrow, module, note in CONSTRUCTION:
        title = "%s | DGME" % eyebrow if slug != "sitio-construccion" else "Sitio en construcción | DGME"
        html = chrome(
            1,
            slug,
            title,
            "Estamos recopilando y organizando la información necesaria para esta sección. Dirección General de Modalidades Educativas.",
            construction_main(1, eyebrow, note),
            module,
        )
        (ROOT / "pages" / ("%s.html" % slug)).write_text(html, encoding="utf-8")

    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    (ROOT / ".gitignore").write_text(".DS_Store\nThumbs.db\ndesktop.ini\n", encoding="utf-8")
    print("paginas listas", len(list((ROOT / "pages").glob("*.html"))) + 1)


if __name__ == "__main__":
    main()
