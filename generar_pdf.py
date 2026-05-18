"""
Portafolio PDF — Jorge Ezequiel Uc Vázquez
Estilo editorial VML: blanco / negro, tipografía masiva, layout asimétrico.
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate,
    Paragraph, Spacer, Table, TableStyle, Image,
    HRFlowable, KeepTogether, PageBreak, FrameBreak
)
from reportlab.lib.enums import TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfgen import canvas as cv

PAGE_W, PAGE_H = A4

# ── PALETTE (VML: black & white only) ───────────────────────────
BLACK   = colors.HexColor('#000000')
WHITE   = colors.white
GRAY_T  = colors.HexColor('#1a1a1a')   # body text
GRAY_M  = colors.HexColor('#525252')   # meta
GRAY_L  = colors.HexColor('#a3a3a3')   # subtle
GRAY_BG = colors.HexColor('#f4f4f4')   # block background
HAIR    = colors.HexColor('#dcdcdc')   # hairline borders

# ── STYLES ──────────────────────────────────────────────────────
def st(name, **kw):
    return ParagraphStyle(name, **kw)

NAME = st('Name',
    fontName='Helvetica-Bold', fontSize=40, leading=38,
    textColor=BLACK, spaceAfter=2,
    splitLongWords=0)

TITLE_TAG = st('TitleTag',
    fontName='Helvetica-Bold', fontSize=8, leading=10,
    textColor=BLACK, spaceAfter=6)

JOB = st('Job',
    fontName='Helvetica', fontSize=13, leading=16,
    textColor=GRAY_M, spaceAfter=2)

SECTION_LABEL = st('SectionLabel',
    fontName='Helvetica-Bold', fontSize=7.5, leading=10,
    textColor=BLACK, spaceAfter=8)

H_BIG = st('HBig',
    fontName='Helvetica-Bold', fontSize=24, leading=24,
    textColor=BLACK, spaceAfter=10)

H_MED = st('HMed',
    fontName='Helvetica-Bold', fontSize=13, leading=15,
    textColor=BLACK, spaceAfter=4)

ROLE = st('Role',
    fontName='Helvetica-Bold', fontSize=14, leading=17,
    textColor=BLACK, spaceAfter=2)

COMPANY = st('Company',
    fontName='Helvetica', fontSize=10, leading=13,
    textColor=GRAY_M, spaceAfter=2)

PERIOD_RIGHT = st('PeriodRight',
    fontName='Helvetica-Bold', fontSize=9, leading=12,
    textColor=BLACK, alignment=TA_RIGHT)

BODY = st('Body',
    fontName='Helvetica', fontSize=9.5, leading=14,
    textColor=GRAY_T, spaceAfter=4,
    alignment=TA_JUSTIFY)

BULLET = st('Bullet',
    fontName='Helvetica', fontSize=9, leading=13,
    textColor=GRAY_T, spaceAfter=2,
    leftIndent=10, bulletIndent=0)

STAT_NUM = st('StatNum',
    fontName='Helvetica-Bold', fontSize=26, leading=26,
    textColor=BLACK, spaceAfter=2)

STAT_LBL = st('StatLbl',
    fontName='Helvetica', fontSize=7.5, leading=10,
    textColor=GRAY_M, spaceAfter=0)

PROJ_CLIENT = st('ProjClient',
    fontName='Helvetica-Bold', fontSize=7, leading=9,
    textColor=BLACK, spaceAfter=4)

PROJ_TITLE = st('ProjTitle',
    fontName='Helvetica-Bold', fontSize=12, leading=14,
    textColor=BLACK, spaceAfter=4)

PROJ_DESC = st('ProjDesc',
    fontName='Helvetica', fontSize=8.5, leading=12,
    textColor=GRAY_T, spaceAfter=0)

SKILL_KEY = st('SkillKey',
    fontName='Helvetica-Bold', fontSize=9, leading=12,
    textColor=BLACK, spaceAfter=0)

SKILL_VAL = st('SkillVal',
    fontName='Helvetica', fontSize=9, leading=13,
    textColor=GRAY_T, spaceAfter=0)

FOOTER = st('Footer',
    fontName='Helvetica', fontSize=7.5, leading=10,
    textColor=GRAY_M)

# ── HELPERS ─────────────────────────────────────────────────────
def hr(thickness=0.5, color=HAIR, space_b=0, space_a=0):
    return HRFlowable(width='100%', thickness=thickness, color=color,
                      spaceBefore=space_b, spaceAfter=space_a)

def hr_black(thickness=1.2, space_b=0, space_a=0):
    return hr(thickness=thickness, color=BLACK, space_b=space_b, space_a=space_a)

def section_title(label, title_text):
    """Section header: small uppercase label + big bold title, with black bar above."""
    return [
        Spacer(1, 14),
        hr_black(thickness=1.2),
        Spacer(1, 10),
        Paragraph(label.upper(), SECTION_LABEL),
        Paragraph(title_text, H_BIG),
        Spacer(1, 6),
    ]

def bullet(text):
    return Paragraph(f'<font color="#000000"><b>·</b></font>&nbsp;&nbsp;{text}', BULLET)

# ── PAGE FOOTER CANVAS ──────────────────────────────────────────
def draw_page_furniture(canvas, doc):
    canvas.saveState()
    # Footer hairline
    canvas.setStrokeColor(HAIR)
    canvas.setLineWidth(0.4)
    canvas.line(2*cm, 1.4*cm, PAGE_W - 2*cm, 1.4*cm)
    # Footer text
    canvas.setFont('Helvetica', 7.5)
    canvas.setFillColor(GRAY_M)
    canvas.drawString(2*cm, 1*cm, 'JORGE EZEQUIEL UC VÁZQUEZ  ·  DIRECTOR CREATIVO & ESTRATEGA DE MARCA  ·  MÉRIDA, MX')
    canvas.drawRightString(PAGE_W - 2*cm, 1*cm, f'PÁG. {doc.page} / 02')
    # Top hairline (under header on subsequent pages)
    if doc.page > 1:
        canvas.setStrokeColor(BLACK)
        canvas.setLineWidth(1.2)
        canvas.line(2*cm, PAGE_H - 1.6*cm, PAGE_W - 2*cm, PAGE_H - 1.6*cm)
        canvas.setFont('Helvetica-Bold', 9)
        canvas.setFillColor(BLACK)
        canvas.drawString(2*cm, PAGE_H - 1.25*cm, 'JEU · PORTAFOLIO 2026')
        canvas.drawRightString(PAGE_W - 2*cm, PAGE_H - 1.25*cm, 'JORGEUC.MX')
    canvas.restoreState()

# ── HEADER BLOCK (page 1 only) ──────────────────────────────────
def build_header():
    """Big editorial header: photo + name + tagline."""
    photo = Image(r'E:\Portafolio\jorge-perfil.jpeg', width=4.2*cm, height=5.1*cm, kind='proportional')
    photo.hAlign = 'RIGHT'

    name_block = [
        Paragraph('PORTAFOLIO · 2026', TITLE_TAG),
        Paragraph('Jorge Ezequiel', NAME),
        Paragraph('Uc Vázquez', NAME),
        Spacer(1, 8),
        Paragraph('Director Creativo & Estratega de Marca', JOB),
        Paragraph('Mérida, Yucatán · México', JOB),
    ]

    header = Table(
        [[name_block, photo]],
        colWidths=[11.5*cm, 5*cm]
    )
    header.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
    ]))
    return header

# ── STAT BAND (4 KPIs) ──────────────────────────────────────────
def build_stats():
    stats = [
        ('10+', 'AÑOS DE\nEXPERIENCIA'),
        ('13+', 'PERSONAS\nLIDERADAS'),
        ('$14M+', 'MXN EN LEADS\nGENERADOS'),
        ('200+', 'LEADS CALIFICADOS\nAUTOMOTRIZ'),
    ]
    cells = []
    for num, lbl in stats:
        col = [
            Paragraph(num, STAT_NUM),
            Paragraph(lbl.replace('\n', '<br/>'), STAT_LBL),
        ]
        cells.append(col)

    col_w = (PAGE_W - 4*cm) / 4
    t = Table([cells], colWidths=[col_w]*4)
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 12),
        ('BOTTOMPADDING', (0,0), (-1,-1), 12),
        ('LINEAFTER', (0,0), (-2,-1), 0.4, HAIR),
    ]))
    return t

# ── EXPERIENCE ROW ──────────────────────────────────────────────
def exp_row(period, role, company, body_html, tags):
    period_p = Paragraph(period, st('PR', fontName='Helvetica-Bold',
                                    fontSize=9, leading=11, textColor=BLACK))
    role_block = [
        Paragraph(role, ROLE),
        Paragraph(company, COMPANY),
    ]
    body = [
        Paragraph(body_html, BODY),
        Spacer(1, 4),
        Paragraph(' · '.join(tags),
                  st('Tags', fontName='Helvetica-Bold', fontSize=7.5,
                     leading=10, textColor=GRAY_M))
    ]
    arrow = Paragraph('→', st('Arr', fontName='Helvetica-Bold',
                              fontSize=14, leading=14, textColor=BLACK,
                              alignment=TA_RIGHT))

    t = Table(
        [[period_p, role_block, body, arrow]],
        colWidths=[2.2*cm, 4.5*cm, 9*cm, 0.8*cm]
    )
    t.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 12),
        ('BOTTOMPADDING', (0,0), (-1,-1), 12),
        ('LINEABOVE', (0,0), (-1,0), 0.4, HAIR),
    ]))
    return t

# ── PROJECT CARD ────────────────────────────────────────────────
def project_card(num, client, title, desc):
    block = [
        Paragraph(f'<font color="#000000">CASO {num}</font> &nbsp;·&nbsp; {client}', PROJ_CLIENT),
        Paragraph(title, PROJ_TITLE),
        Paragraph(desc, PROJ_DESC),
    ]
    return block

# ── BUILD STORY ─────────────────────────────────────────────────
story = []

# ─── HEADER ──────────────────────────────────────
story.append(build_header())
story.append(Spacer(1, 14))
story.append(hr_black(thickness=1.2))

# ─── BIG TAGLINE ─────────────────────────────────
story.append(Spacer(1, 18))
story.append(Paragraph(
    '<font color="#000000"><b>Estrategia creativa</b></font> '
    '<font color="#a3a3a3"><i>que se convierte</i></font> '
    '<font color="#000000"><b>en resultados.</b></font>',
    st('Tag', fontName='Helvetica-Bold', fontSize=22, leading=26,
       textColor=BLACK, spaceAfter=0)
))
story.append(Spacer(1, 18))
story.append(hr_black(thickness=1.2))
story.append(build_stats())
story.append(hr_black(thickness=1.2, space_a=2))

# ─── PERFIL ──────────────────────────────────────
story += section_title('Sobre Mí / 01', 'Director creativo. Estratega.<br/>Líder de equipos.')
story.append(Paragraph(
    'Director Creativo Senior con <b>10 años</b> liderando equipos multidisciplinarios en diseño, '
    'marketing digital y estrategia de marca. Especialista en posicionamiento de marca, generación de '
    'leads de alto valor y ejecución de campañas integradas que generan resultados medibles. '
    'Experiencia comprobada en industrias diversas: inmobiliaria, automotriz, salud, servicios funerarios '
    'y deportivo internacional.',
    BODY
))
story.append(Spacer(1, 8))
story.append(Paragraph(
    'Mi fortaleza está en la intersección entre <b>creatividad estratégica, liderazgo de equipos y '
    'ejecución orientada a resultados</b>. Entiendo que diseño y marketing no son disciplinas aisladas, '
    'sino herramientas integradas para cumplir objetivos de negocio.',
    BODY
))

# ─── EXPERIENCIA ─────────────────────────────────
story += section_title('Experiencia / 02', 'Diez años. Cuatro empresas.')

story.append(exp_row(
    '2023 — Hoy',
    'Director Creativo',
    'Bancorp · Mérida, Yucatán',
    'Liderazgo integral de <b>13+ personas</b>: editores de video, desarrolladores UX/UI, copywriters, '
    'analistas de datos, community managers y traffickers. Resultados: <b>200+ leads</b> calificados en '
    'Carshop (automotriz), <b>$14M+ MXN</b> en valor de leads inmobiliarios, Light Towers 70% vendido, '
    'Blas Cancún ganador de premio internacional 2025-2026, Eme Red Hospitalaria 100% vendido.',
    ['META ADS', 'GOOGLE ADS', 'TIKTOK ADS', 'TV AZTECA', 'LIDERAZGO', 'HUBSPOT']
))

story.append(exp_row(
    '2024',
    'Líder Creativo',
    'Comonsens · Mérida, Yucatán',
    'Agencia de marketing digital especializada en desarrollos inmobiliarios y productos deportivos '
    'internacionales. Lideré la estrategia creativa de <b>introducción de Aurum Bikes</b> — marca italiana '
    'fundada por Alberto Contador e Iván Basso — al mercado mexicano. Transición progresiva hacia '
    'responsabilidades integrales de marketing.',
    ['AURUM BIKES', 'DIRECCIÓN DE ARTE', 'REAL ESTATE', 'MARKETING DIGITAL']
))

story.append(exp_row(
    '2022 — 2024',
    'Líder Creativo',
    'Capillas Señoriales · Mérida, Yucatán',
    'Líder Creativo en la empresa funeraria más grande de Guatemala durante su expansión a México. '
    'Reposicionamiento integral de marca y desarrollo de <b>Cementerios del Mar</b> — perlas funerarias '
    'sumergidas en arrecifes memoriales, producto único en el país que diferenció a la marca en una '
    'industria tradicional.',
    ['REPOSICIONAMIENTO', 'INNOVACIÓN DE PRODUCTO', 'BRAND STRATEGY']
))

story.append(exp_row(
    '2016 — 2022',
    'Diseñador Gráfico & Líder Creativo',
    'Consejo de Ciencia de Campeche',
    'Base sólida de carrera profesional en institución pública de ciencia y tecnología. '
    'Crecimiento de diseñador a líder del equipo creativo, dominando identidad visual, comunicación '
    'institucional y gestión de proyectos.',
    ['ADOBE SUITE', 'IDENTIDAD VISUAL', 'EDITORIAL', 'LIDERAZGO']
))
story.append(hr(thickness=0.4, color=HAIR))

# ─── PAGE BREAK ──────────────────────────────────
story.append(PageBreak())

# ─── PROYECTOS ───────────────────────────────────
story += section_title('Trabajo / 03', 'Casos que cuentan<br/>cómo se hace.')

projects = [
    ('01', 'CARSHOP · BANCORP · AUTOMOTRIZ',
     'Carshop — "Los Seminuevos Más Nuevo"',
     'Campaña integrada 360° para plataforma de autos seminuevos, competencia directa de Kavak. '
     'Dirección creativa en Meta Ads, Google Ads, TikTok Ads y publicidad en TV Azteca (partidos de '
     'la Selección Mexicana). <b>Resultado: 200+ leads calificados.</b>'),

    ('02', 'AURUM BIKES · CONTADOR & BASSO · ITALIA → MX',
     'Aurum Bikes — Introducción al mercado mexicano',
     'Marca italiana de bicicletas premium de alto rendimiento fundada por los ciclistas '
     'profesionales <b>Alberto Contador</b> e <b>Iván Basso</b>. Estrategia creativa de introducción al '
     'mercado mexicano para las líneas Magma, Essentia y Manto.'),

    ('03', 'BLAS CANCÚN · REAL ESTATE · LUJO',
     'Blas Cancún — Award Winner 2025–2026',
     'Departamentos frente al mar en Puerto Cancún con arquitectura residencial de lujo. '
     '<b>Central & South America Property Awards</b> — categoría Residential High Rise Architecture.'),

    ('04', 'EME RED HOSPITALARIA · SALUD',
     'Eme Red — 100% del proyecto vendido',
     'Red hospitalaria multi-especialidad con presencia en Cancún y otras ciudades. Campañas integradas '
     'de marketing digital que lograron el cierre total del proyecto.'),

    ('05', 'LIGHT TOWERS · BANCORP · PININFARINA',
     'Light Towers — 70% del proyecto vendido',
     'Proyecto inmobiliario con diseño arquitectónico de Pininfarina, firma italiana de renombre '
     'mundial. Estrategia creativa de posicionamiento premium.'),

    ('06', 'CAPILLAS SEÑORIALES · INNOVACIÓN',
     'Cementerios del Mar — Un producto que no existía',
     'Perlas funerarias sumergidas en arrecifes memoriales en playas de Mérida y Cancún. Producto único '
     'en México con impacto ambiental positivo que diferenció a Capillas Señoriales en una industria '
     'tradicional.'),

    ('07', 'ACALAI BEACH · REAL ESTATE',
     'Acalai Beach Residences',
     'Residencias frente al mar con concepto innovador y apertura a pagos en criptomonedas. '
     'Posicionamiento dirigido a compradores internacionales.'),
]

# Render in 2-column rows
rows_data = []
for i in range(0, len(projects), 2):
    row = []
    for j in range(2):
        if i + j < len(projects):
            num, client, title, desc = projects[i+j]
            row.append(project_card(num, client, title, desc))
        else:
            row.append([Paragraph(' ', BODY)])
    rows_data.append(row)

col_w = (PAGE_W - 4*cm) / 2
for left, right in rows_data:
    tbl = Table([[left, right]], colWidths=[col_w, col_w])
    tbl.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 14),
        ('TOPPADDING', (0,0), (-1,-1), 14),
        ('BOTTOMPADDING', (0,0), (-1,-1), 14),
        ('LINEABOVE', (0,0), (-1,0), 0.4, HAIR),
        ('LINEAFTER', (0,0), (0,-1), 0.4, HAIR),
    ]))
    story.append(tbl)
story.append(hr(thickness=0.4, color=HAIR))

# ─── LO QUE HAGO ─────────────────────────────────
story += section_title('Lo Que Hago / 04', 'Cuatro disciplinas. Una sola estrategia.')

skills = [
    ('LIDERAZGO',
     'Dirección creativa · Construcción de equipos 13+ · Mentoría · '
     'KPIs y métricas · Toma de decisiones estratégica · Gestión multi-proyecto'),
    ('MARKETING DIGITAL',
     'Meta Ads (Facebook, Instagram) · Google Ads · TikTok Ads · '
     'Campañas integradas 360° · Google Analytics · Medios tradicionales (TV)'),
    ('DISEÑO & CREATIVIDAD',
     'Adobe Photoshop · Illustrator · Premiere Pro · After Effects · '
     'InDesign · Identidad visual · Branding · Dirección de arte'),
    ('CRM & HERRAMIENTAS',
     'Monday.com · Asana · HubSpot CRM · GoHighLevel · Sicop (Automotriz) · '
     'Meta Business Suite · Miami Ad School (Planning)'),
]

skill_rows = []
for key, val in skills:
    skill_rows.append([
        Paragraph(key, SKILL_KEY),
        Paragraph(val, SKILL_VAL)
    ])
skills_tbl = Table(skill_rows, colWidths=[4*cm, None])
skills_tbl.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('LEFTPADDING', (0,0), (-1,-1), 0),
    ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ('TOPPADDING', (0,0), (-1,-1), 10),
    ('BOTTOMPADDING', (0,0), (-1,-1), 10),
    ('LINEBELOW', (0,0), (-1,-2), 0.4, HAIR),
]))
story.append(skills_tbl)

# ─── INDUSTRIAS BAND ─────────────────────────────
story.append(Spacer(1, 12))
story.append(hr_black(thickness=1.2))
story.append(Spacer(1, 10))
story.append(Paragraph('Industrias con experiencia'.upper(), SECTION_LABEL))
story.append(Paragraph(
    '<b>Inmobiliario.</b> <i>Automotriz.</i> <b>Salud.</b> '
    '<i>Servicios funerarios.</i> <b>Institucional.</b> '
    '<i>Deportivo premium internacional.</i>',
    st('Ind', fontName='Helvetica-Bold', fontSize=14, leading=18,
       textColor=BLACK)
))
story.append(Spacer(1, 10))
story.append(hr_black(thickness=1.2))

# ─── FORMACIÓN ──────────────────────────────────
story += section_title('Formación / 05', 'Educación y capacitación continua.')

edu = [
    ('LIC.', 'Lic. en Diseño Gráfico', 'Universidad Guadalupe Victoria · Campeche, MX · 2017'),
    ('CURSO', 'Planning y Estrategia', 'Miami Ad School, México · Publicidad estratégica'),
    ('CERT.', 'Asesorías con Google + Meta', 'Capacitación directa con los equipos oficiales'),
]
edu_rows = []
for tag, title, sub in edu:
    edu_rows.append([
        Paragraph(tag, st('ET', fontName='Helvetica-Bold', fontSize=8,
                          leading=10, textColor=BLACK)),
        [
            Paragraph(title, H_MED),
            Paragraph(sub, st('ES', fontName='Helvetica', fontSize=8.5,
                              leading=11, textColor=GRAY_M))
        ]
    ])
edu_tbl = Table(edu_rows, colWidths=[1.8*cm, None])
edu_tbl.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('LEFTPADDING', (0,0), (-1,-1), 0),
    ('TOPPADDING', (0,0), (-1,-1), 10),
    ('BOTTOMPADDING', (0,0), (-1,-1), 10),
    ('LINEBELOW', (0,0), (-1,-2), 0.4, HAIR),
]))
story.append(edu_tbl)

# ─── CONTACTO BLOCK ──────────────────────────────
story.append(Spacer(1, 18))
story.append(hr_black(thickness=1.2))
story.append(Spacer(1, 14))
story.append(Paragraph('Contacto / 06'.upper(), SECTION_LABEL))
story.append(Paragraph(
    'Conectemos y hagamos algo <i>grande.</i>',
    st('CT', fontName='Helvetica-Bold', fontSize=22, leading=24,
       textColor=BLACK)
))
story.append(Spacer(1, 12))

contact_data = [[
    [
        Paragraph('CORREO', SECTION_LABEL),
        Paragraph(
            '<a href="mailto:vazqueze28@gmail.com">vazqueze28@gmail.com</a>',
            st('Lnk1', fontName='Helvetica-Bold', fontSize=9, leading=12,
               textColor=BLACK, underline=True)
        ),
        Spacer(1, 8),
        Paragraph('UBICACIÓN', SECTION_LABEL),
        Paragraph('Mérida, Yucatán<br/>México', BODY),
    ],
    [
        Paragraph('LINKEDIN', SECTION_LABEL),
        Paragraph(
            '<a href="https://linkedin.com/in/jorge-ezequiel-uc-vazquez-bab496212/">'
            'linkedin.com/in/jorge-ezequiel-uc-vazquez</a>',
            st('Lnk2', fontName='Helvetica', fontSize=9, leading=12,
               textColor=BLACK, underline=True)
        ),
        Spacer(1, 8),
        Paragraph('PORTAFOLIO', SECTION_LABEL),
        Paragraph(
            '<a href="https://foresflame.github.io/portfolio/">foresflame.github.io/portfolio</a>',
            st('Lnk3', fontName='Helvetica', fontSize=9, leading=12,
               textColor=BLACK, underline=True)
        ),
    ],
    [
        Paragraph('MODALIDAD', SECTION_LABEL),
        Paragraph('Remoto · Presencial<br/>México y LATAM', BODY),
        Spacer(1, 8),
        Paragraph('TIEMPO DE RESPUESTA', SECTION_LABEL),
        Paragraph('Menos de 24 horas', BODY),
    ],
]]
ctbl = Table(contact_data, colWidths=[(PAGE_W - 4*cm)/3]*3)
ctbl.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('LEFTPADDING', (0,0), (-1,-1), 0),
    ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ('TOPPADDING', (0,0), (-1,-1), 0),
]))
story.append(ctbl)

# ─── BUILD DOCUMENT ─────────────────────────────────────────────
doc = BaseDocTemplate(
    r'E:\Portafolio\portafolio_jorge_uc_v2.pdf',
    pagesize=A4,
    leftMargin=2*cm, rightMargin=2*cm,
    topMargin=2*cm, bottomMargin=2*cm,
    title='Portafolio — Jorge Ezequiel Uc Vázquez',
    author='Jorge Ezequiel Uc Vázquez',
    subject='Director Creativo & Estratega de Marca · 2026',
)

frame = Frame(
    doc.leftMargin, doc.bottomMargin,
    doc.width, doc.height,
    leftPadding=0, rightPadding=0,
    topPadding=0, bottomPadding=0,
    id='main'
)

doc.addPageTemplates([
    PageTemplate(id='all', frames=frame, onPage=draw_page_furniture)
])

doc.build(story)
print('PDF generado: E:\\Portafolio\\portafolio_jorge_uc_v2.pdf')
