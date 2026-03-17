# -*- coding: utf-8 -*-
"""
CV ATS-friendly – Cheikhna Ibrahim Diagana
Fond blanc pur · Deux colonnes simples · Pas de tables décoratives
Contenu en Paragraph flowables = parseable par tous les ATS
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

OUT = os.path.join(os.path.dirname(__file__), "CV_Diagana_AI_Developer.pdf")

PW, PH = A4

# ── Mise en page ─────────────────────────────────────────────────────────────
ML, MR  = 15 * mm, 11 * mm
MB      = 10 * mm
UW      = PW - ML - MR

MAIN_W  = UW * 0.615
GAP     = 5 * mm
SIDE_W  = UW - MAIN_W - GAP

HDR_H   = 52   # pt — zone header

# ── Couleurs ─────────────────────────────────────────────────────────────────
C_BLU   = colors.HexColor("#1B4FD8")   # titres section
C_DARK  = colors.HexColor("#1C1C1C")   # nom, société
C_MID   = colors.HexColor("#3A3A3A")   # texte principal
C_SOFT  = colors.HexColor("#6B7280")   # méta, dates
C_LINE  = colors.HexColor("#D1D5DB")   # séparateurs
WHITE   = colors.white

# ── Styles ───────────────────────────────────────────────────────────────────
def sty(name, fn="Helvetica", fs=9, ld=None, col=C_MID, **kw):
    return ParagraphStyle(name, fontName=fn, fontSize=fs,
                          leading=ld or round(fs * 1.45),
                          textColor=col, **kw)

# Main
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

# Sidebar
sSEC_S = sty("SCS", "Helvetica-Bold", 8.5, 10,  C_BLU,  spaceBefore=18, spaceAfter=3, letterSpacing=0.8)
sCONT  = sty("CNT", "Helvetica",      9.5, 14,  C_MID)
sCLBL  = sty("CLB", "Helvetica-Bold", 8,   10,  C_SOFT, spaceBefore=10, spaceAfter=2, letterSpacing=0.3)
sCVAL  = sty("CVL", "Helvetica",      9,   13,  C_MID)
sLANG  = sty("LNG", "Helvetica",      9.5, 14,  C_MID)
sINT   = sty("INT", "Helvetica",      9,   13,  C_MID)

# ── Helpers ──────────────────────────────────────────────────────────────────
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


# ── Colonne principale ────────────────────────────────────────────────────────
def main_story():
    s = []

    # PROFIL
    s += sec_m("Profil")
    s.append(Paragraph(
        "Ingénieur en formation à l&#8217;<b>ISEP</b>, spécialisé en Architecture de Systèmes "
        "d&#8217;Information, avec une forte dominante en <b>Intelligence Artificielle</b> et "
        "Cloud Computing. "
        "Actuellement <b>Software Developer chez PartnerRe</b>, je participe à la migration, "
        "maintenance et évolution de systèmes critiques dans un environnement hybride. "
        "Mon parcours combine développement full-stack, intégration IA, et gouvernance SI, "
        "soutenu par une expérience entrepreneuriale et une approche orientée produit. "
        "Je souhaite contribuer à la mise en production de <b>solutions IA à grande échelle</b>, "
        "en alliant rigueur technique, innovation et performance.",
        sPROF))
    s.append(Spacer(1, 8))

    # EXPÉRIENCES
    s += sec_m("Expériences Professionnelles")

    def job(co, period, role, bullets, sub=None):
        # Ligne société / période côte-à-côte via tabulation manuelle
        s.append(Paragraph(
            f'<b>{co}</b>'
            f'<font name="Helvetica" size="8.5" color="#6B7280">   –   {period}</font>',
            sCO))
        s.append(Paragraph(role, sROLE))
        if sub:
            s.append(Paragraph(sub, sSUB))
        for b in bullets:
            s.append(bul(b))
        s.append(Spacer(1, 5))

    job("PartnerRe", "Sept. 2023 – Présent",
        "Software Developer  \u2192  AI Developer (poste visé)", [
        "Responsable de la migration des systèmes TAWORKFLOW, CWSWF et autres applications internes vers des architectures modernes et maintenables.",
        "Développement, maintenance et ajout de nouvelles fonctionnalités sur plusieurs systèmes critiques.",
        "Collaboration avec les équipes d&#8217;architecture et de data pour assurer la cohérence technique et la performance des solutions.",
        "Contribution à la documentation technique, à la gestion des incidents et à l&#8217;amélioration continue des processus de développement.",
    ])

    job("Projets Entrepreneuriaux", "2022 – Présent",
        "Fondateur &amp; Architecte SI", [
        "<b>KoumbiMarket</b> – Marketplace e-commerce avec moteur de recommandation IA et gestion des vendeurs (React, Node.js, Supabase).",
        "<b>ByusEvent</b> – Plateforme de gestion et billetterie d&#8217;événements avec automatisation des notifications et analyse de données.",
        "<b>Koumbilog</b> – Outil de suivi logistique et gestion des livraisons, intégrant des tableaux de bord temps réel (Azure, Docker).",
        "<b>Sphertana</b> – Assistant IA conversationnel (LLMs, RAG) pour accompagnement à la décision et automatisation de tâches métier.",
        "Déploiement cloud-native sur Azure ; CI/CD GitHub Actions ; cycle produit complet de la conception à la mise en production.",
        ], sub="KoumbiMarket · ByusEvent · Koumbilog · Sphertana")

    job("FNAC", "2019 – Présent",
        "Spécialiste Technique – Produits Photo &amp; Informatique", [
        "Expertise produit, conseil client et formation des équipes de vente sur les nouvelles technologies.",
        "Communication technique et pédagogie ; contribution à la fidélisation client par la qualité du conseil.",
    ])

    job("Photographe Indépendant", "2015 – Présent",
        "Créatif visuel – Événementiel · Architecture · Portrait", [
        "Réalisation de projets visuels et maîtrise des outils de retouche/traitement d&#8217;image.",
    ])

    # FORMATION
    s += sec_m("Formation")

    def edu(school, degree, meta):
        s.append(Paragraph(school, sESCH))
        if degree:
            s.append(Paragraph(degree, sEDEG))
        s.append(Paragraph(meta, sEMET))
        s.append(Spacer(1, 6))

    edu("ISEP – Institut Supérieur d&#8217;Électronique de Paris",
        "Diplôme d&#8217;Ingénieur – Architecture des Systèmes d&#8217;Information",
        "2023 – 2026  |  Cloud · Sécurité · IA &amp; Data  |  Projets 18/20 \u2192 20/20")
    edu("Sorbonne Université",
        "Licence Informatique – Algorithmique · POO · Structures de données",
        "2021 – 2023")

    return s


# ── Sidebar ───────────────────────────────────────────────────────────────────
def side_story():
    s = []

    # CONTACT
    s += sec_s("Contact")
    for val in ["cheikhnaibrahim.diagana@partnerre.com", "cicdiagana@gmail.com", "06 16 19 35 92", "Paris, France"]:
        s.append(Paragraph(val, sCONT))
        s.append(Spacer(1, 5))
    s.append(Spacer(1, 14))

    # COMPÉTENCES
    s += sec_s("Compétences")
    groups = [
        ("IA &amp; LLM",               "Azure AI, LLMs, RAG,<br/>Agents IA, Streamlit"),
        ("MLOps &amp; Data",            "Docker, CI/CD, Azure DevOps"),
        ("Cloud &amp; Infra",           "Azure, Supabase, GitHub Actions"),
        ("Langages &amp; Frameworks",   "Python, Node.js, React, Angular, SQL"),
        ("Architecture",                "UML, API REST, Monitoring,<br/>Sécurité SI"),
    ]
    for lbl, items in groups:
        s.append(Paragraph(lbl, sCLBL))
        s.append(Paragraph(items, sCVAL))
        s.append(Spacer(1, 6))
    s.append(Spacer(1, 14))

    # LANGUES
    s += sec_s("Langues")
    for name, level in [("Français", "Natif"),
                        ("Anglais",  "Courant – C1"),
                        ("Arabe",    "Intermédiaire – B1")]:
        s.append(Paragraph(f"<b>{name}</b>  –  {level}", sLANG))
        s.append(Spacer(1, 6))
    s.append(Spacer(1, 14))

    # SOFT SKILLS
    s += sec_s("Soft Skills")
    s.append(Paragraph(
        "Autonomie · Rigueur · Curiosité<br/>"
        "Esprit d&#8217;équipe · Créativité · Vision produit",
        sCVAL))
    s.append(Spacer(1, 14))

    # CENTRES D'INTÉRÊT
    s += sec_s("Centres d'intérêt")
    s.append(Paragraph(
        "Photographie · IA visuelle<br/>"
        "Entrepreneuriat · Sport · Innovation",
        sINT))

    return s


# ── Build ─────────────────────────────────────────────────────────────────────
def build():
    c = pdfcanvas.Canvas(OUT, pagesize=A4)
    c.setTitle("CV – Cheikhna Ibrahim Diagana")
    c.setAuthor("Cheikhna Ibrahim Diagana")

    # ── Header ──────────────────────────────────────────────────────────────
    # Thin blue accent bar at very top
    c.setFillColor(C_BLU)
    c.rect(0, PH - 4, PW, 4, fill=1, stroke=0)

    # Name
    c.setFont("Helvetica-Bold", 21)
    c.setFillColor(C_DARK)
    c.drawString(ML, PH - 24, "Cheikhna Ibrahim Diagana")

    # Title
    c.setFont("Helvetica", 9.5)
    c.setFillColor(C_BLU)
    c.drawString(ML, PH - 37, "Ingénieur IA  ·  Software Developer  ·  Architecte SI")

    # Separator line
    c.setStrokeColor(C_LINE)
    c.setLineWidth(1)
    c.line(ML, PH - HDR_H, PW - MR, PH - HDR_H)

    # ── Vertical divider between columns ────────────────────────────────────
    body_top = PH - HDR_H - 3
    body_h   = body_top - MB
    vsep_x   = ML + MAIN_W + GAP / 2

    c.setStrokeColor(C_LINE)
    c.setLineWidth(0.5)
    c.line(vsep_x, MB + 4, vsep_x, body_top)

    # ── Frames ──────────────────────────────────────────────────────────────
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
    print(f"PDF généré : {OUT}")


if __name__ == "__main__":
    build()
