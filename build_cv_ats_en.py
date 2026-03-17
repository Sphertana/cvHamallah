# -*- coding: utf-8 -*-
"""
CV ATS-friendly (English) – Cheikhna Ibrahim Diagana
Same layout as build_cv_ats.py — all content translated to English
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Spacer, HRFlowable
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.platypus.frames import Frame
from reportlab.pdfgen import canvas as pdfcanvas
import os

OUT = os.path.join(os.path.dirname(__file__), "CV_Diagana_AI_Developer_EN.pdf")

PW, PH = A4

ML, MR  = 15 * mm, 11 * mm
MB      = 10 * mm
UW      = PW - ML - MR

MAIN_W  = UW * 0.615
GAP     = 5 * mm
SIDE_W  = UW - MAIN_W - GAP

HDR_H   = 52

C_BLU   = colors.HexColor("#1B4FD8")
C_DARK  = colors.HexColor("#1C1C1C")
C_MID   = colors.HexColor("#3A3A3A")
C_SOFT  = colors.HexColor("#6B7280")
C_LINE  = colors.HexColor("#D1D5DB")
WHITE   = colors.white

def sty(name, fn="Helvetica", fs=9, ld=None, col=C_MID, **kw):
    return ParagraphStyle(name, fontName=fn, fontSize=fs,
                          leading=ld or round(fs * 1.45),
                          textColor=col, **kw)

sSEC   = sty("SEC", "Helvetica-Bold", 8.5, 10,  C_BLU,  spaceBefore=10, spaceAfter=2, letterSpacing=0.8)
sPROF  = sty("PRF", "Helvetica",      9.5, 15,  C_MID)
sCO    = sty("CO",  "Helvetica-Bold", 10,  13,  C_DARK)
sPER   = sty("PER", "Helvetica",      7.5, 10,  C_SOFT, alignment=TA_RIGHT)
sROLE  = sty("ROL", "Helvetica-Bold", 9,   12,  C_BLU,  spaceAfter=2)
sSUB   = sty("SUB", "Helvetica-Oblique", 8.5, 11, C_SOFT, spaceAfter=3)
sBUL   = sty("BUL", "Helvetica",      9,   13,  C_MID,  leftIndent=9, firstLineIndent=-7)
sESCH  = sty("ESC", "Helvetica-Bold", 10,  13,  C_DARK)
sEDEG  = sty("EDG", "Helvetica-Oblique", 9, 12, C_MID)
sEMET  = sty("EMT", "Helvetica",      8.5, 12,  C_SOFT)

sSEC_S = sty("SCS", "Helvetica-Bold", 8.5, 10,  C_BLU,  spaceBefore=18, spaceAfter=3, letterSpacing=0.8)
sCONT  = sty("CNT", "Helvetica",      9.5, 14,  C_MID)
sCLBL  = sty("CLB", "Helvetica-Bold", 8,   10,  C_SOFT, spaceBefore=10, spaceAfter=2, letterSpacing=0.3)
sCVAL  = sty("CVL", "Helvetica",      9,   13,  C_MID)
sLANG  = sty("LNG", "Helvetica",      9.5, 14,  C_MID)
sINT   = sty("INT", "Helvetica",      9,   13,  C_MID)

def hr_main():
    return HRFlowable(width=MAIN_W, thickness=0.7, color=C_LINE,
                      spaceBefore=0, spaceAfter=2)

def hr_side():
    return HRFlowable(width=SIDE_W, thickness=0.7, color=C_LINE,
                      spaceBefore=0, spaceAfter=2)

def sec_m(txt):
    return [Paragraph(txt.upper(), sSEC), hr_main()]

def sec_s(txt):
    return [Paragraph(txt.upper(), sSEC_S), hr_side()]

def bul(txt):
    return Paragraph(f"&#8226; {txt}", sBUL)


# ── Main column ───────────────────────────────────────────────────────────────
def main_story():
    s = []

    # PROFILE
    s += sec_m("Profile")
    s.append(Paragraph(
        "Software engineer in training at <b>ISEP</b> (Paris), specialising in "
        "Information Systems Architecture, with a strong focus on <b>Artificial Intelligence</b> "
        "and Cloud Computing. "
        "Currently <b>Software Developer at PartnerRe</b>, contributing to the migration, "
        "maintenance and evolution of critical systems in a hybrid environment. "
        "My background combines full-stack development, AI integration and IT governance, "
        "backed by entrepreneurial experience and a product-driven mindset. "
        "I am eager to contribute to the deployment of <b>AI solutions at scale</b>, "
        "combining technical rigour, innovation and performance.",
        sPROF))
    s.append(Spacer(1, 10))

    # EXPERIENCE
    s += sec_m("Professional Experience")

    def job(co, period, role, bullets, sub=None):
        s.append(Paragraph(
            f'<b>{co}</b>'
            f'<font name="Helvetica" size="8.5" color="#6B7280">   \u2013   {period}</font>',
            sCO))
        s.append(Paragraph(role, sROLE))
        if sub:
            s.append(Paragraph(sub, sSUB))
        for b in bullets:
            s.append(bul(b))
        s.append(Spacer(1, 7))

    job("PartnerRe", "Sept. 2023 \u2013 Present",
        "Software Developer  \u2192  AI Developer (target role)", [
        "Leading the migration of TAWORKFLOW, CWSWF and other internal applications to modern, maintainable architectures.",
        "Development, maintenance and feature enhancement across multiple critical business systems.",
        "Collaboration with architecture and data teams to ensure technical consistency and solution performance.",
        "Contribution to technical documentation, incident management and continuous improvement of development processes.",
    ])

    job("Entrepreneurial Projects", "2022 \u2013 Present",
        "Founder &amp; IT Architect", [
        "<b>KoumbiMarket</b> \u2013 E-commerce marketplace with an AI recommendation engine and multi-vendor management (React, Node.js, Supabase).",
        "<b>ByusEvent</b> \u2013 Event management and ticketing platform with automated notifications and data analytics.",
        "<b>Koumbilog</b> \u2013 Logistics tracking and delivery management tool with real-time dashboards (Azure, Docker).",
        "<b>Sphertana</b> \u2013 Conversational AI assistant (LLMs, RAG) for decision support and business task automation.",
        "Cloud-native deployment on Azure; CI/CD via GitHub Actions; full product lifecycle from design to production.",
        ], sub="KoumbiMarket \u00b7 ByusEvent \u00b7 Koumbilog \u00b7 Sphertana")

    job("FNAC", "2019 \u2013 Present",
        "Technical Specialist \u2013 Photo &amp; IT Products", [
        "Product expertise, customer advisory and sales team training on new technologies.",
        "Technical communication and pedagogy; customer loyalty through quality of advice.",
    ])

    job("Freelance Photographer", "2015 \u2013 Present",
        "Visual Creative \u2013 Events \u00b7 Architecture \u00b7 Portrait", [
        "Visual project production and mastery of image editing and processing tools.",
    ])

    # EDUCATION
    s += sec_m("Education")

    def edu(school, degree, meta):
        s.append(Paragraph(school, sESCH))
        if degree:
            s.append(Paragraph(degree, sEDEG))
        s.append(Paragraph(meta, sEMET))
        s.append(Spacer(1, 6))

    edu("ISEP \u2013 Institut Superieur d'Electronique de Paris",
        "Master of Engineering \u2013 Information Systems Architecture",
        "2023 \u2013 2026  |  Cloud \u00b7 Cybersecurity \u00b7 AI &amp; Data  |  Projects graded 18/20 \u2192 20/20")
    edu("Sorbonne University",
        "Bachelor of Computer Science \u2013 Algorithms \u00b7 OOP \u00b7 Data Structures",
        "2021 \u2013 2023")

    return s


# ── Sidebar ───────────────────────────────────────────────────────────────────
def side_story():
    s = []

    # CONTACT
    s += sec_s("Contact")
    for val in ["cheikhnaibrahim.diagana@partnerre.com", "cicdiagana@gmail.com", "+33 6 16 19 35 92", "Paris, France"]:
        s.append(Paragraph(val, sCONT))
        s.append(Spacer(1, 5))
    s.append(Spacer(1, 14))

    # SKILLS
    s += sec_s("Skills")
    groups = [
        ("AI &amp; LLM",            "Azure AI, LLMs, RAG,<br/>AI Agents, Streamlit"),
        ("MLOps &amp; Data",        "Docker, CI/CD, Azure DevOps"),
        ("Cloud &amp; Infra",       "Azure, Supabase, GitHub Actions"),
        ("Languages &amp; Frameworks", "Python, Node.js, React, Angular, SQL"),
        ("Architecture",            "UML, REST API, Monitoring,<br/>IT Security"),
    ]
    for lbl, items in groups:
        s.append(Paragraph(lbl, sCLBL))
        s.append(Paragraph(items, sCVAL))
        s.append(Spacer(1, 6))
    s.append(Spacer(1, 14))

    # LANGUAGES
    s += sec_s("Languages")
    for name, level in [("French",  "Native"),
                        ("English", "Fluent \u2013 C1"),
                        ("Arabic",  "Intermediate \u2013 B1")]:
        s.append(Paragraph(f"<b>{name}</b>  \u2013  {level}", sLANG))
        s.append(Spacer(1, 6))
    s.append(Spacer(1, 14))

    # SOFT SKILLS
    s += sec_s("Soft Skills")
    s.append(Paragraph(
        "Autonomy \u00b7 Rigour \u00b7 Curiosity<br/>"
        "Team spirit \u00b7 Creativity \u00b7 Product vision",
        sCVAL))
    s.append(Spacer(1, 14))

    # INTERESTS
    s += sec_s("Interests")
    s.append(Paragraph(
        "Photography \u00b7 AI &amp; Computer Vision<br/>"
        "Entrepreneurship \u00b7 Sport \u00b7 Innovation",
        sINT))

    return s


# ── Build ─────────────────────────────────────────────────────────────────────
def build():
    c = pdfcanvas.Canvas(OUT, pagesize=A4)
    c.setTitle("Resume \u2013 Cheikhna Ibrahim Diagana")
    c.setAuthor("Cheikhna Ibrahim Diagana")

    c.setFillColor(C_BLU)
    c.rect(0, PH - 4, PW, 4, fill=1, stroke=0)

    c.setFont("Helvetica-Bold", 21)
    c.setFillColor(C_DARK)
    c.drawString(ML, PH - 24, "Cheikhna Ibrahim Diagana")

    c.setFont("Helvetica", 9.5)
    c.setFillColor(C_BLU)
    c.drawString(ML, PH - 37, "AI Engineer  \u00b7  Software Developer  \u00b7  IT Architect")

    c.setStrokeColor(C_LINE)
    c.setLineWidth(1)
    c.line(ML, PH - HDR_H, PW - MR, PH - HDR_H)

    body_top = PH - HDR_H - 3
    body_h   = body_top - MB
    vsep_x   = ML + MAIN_W + GAP / 2

    c.setStrokeColor(C_LINE)
    c.setLineWidth(0.5)
    c.line(vsep_x, MB + 4, vsep_x, body_top)

    SIDE_X = ML + MAIN_W + GAP

    f_main = Frame(ML, MB, MAIN_W, body_h,
                   leftPadding=0, rightPadding=3,
                   topPadding=4, bottomPadding=0,
                   showBoundary=0, id="main")
    f_side = Frame(SIDE_X, MB, SIDE_W, body_h,
                   leftPadding=5, rightPadding=0,
                   topPadding=4, bottomPadding=0,
                   showBoundary=0, id="side")

    f_main.addFromList(main_story(), c)
    f_side.addFromList(side_story(), c)

    c.save()
    print(f"PDF generated: {OUT}")


if __name__ == "__main__":
    build()
