# -*- coding: utf-8 -*-
"""TERAVION - Styles, helpers et gabarits pour les dossiers institutionnels A4."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, Image, PageBreak,
                                KeepTogether, HRFlowable, NextPageTemplate)
from reportlab.platypus.tableofcontents import TableOfContents

BASE = os.path.dirname(os.path.abspath(__file__))
PW, PH = A4  # 595.27 x 841.89

# --- Palette (extraite de la planche de marque TERAVION) ---
NAVY = HexColor("#0A3A4E")
NAVY_DARK = HexColor("#062E3F")
NAVY_MID = HexColor("#14506B")
GREEN = HexColor("#0F7A38")
GREEN_MID = HexColor("#1E9E4A")
GREEN_LIGHT = HexColor("#69B44C")
GREEN_PALE = HexColor("#EDF4EC")
GRAY_BG = HexColor("#EEF2F4")
GRAY_LINE = HexColor("#D3DDE2")
GRAY_TEXT = HexColor("#43525C")
INK = HexColor("#24333D")
INK_SOFT = HexColor("#33424D")

PORTEUR = "Mohamed Amine Boumaghdar"
EMAIL = "teravioninvest@gmail.com"
TEL = "0605909505"
SLOGAN = "Ensemble pour un Maroc plus durable"

# --- Fonts Montserrat ---
def _font(name, file):
    pdfmetrics.registerFont(TTFont(name, os.path.join(BASE, "fonts", file)))

_font("Montserrat", "Montserrat-Regular.ttf")
_font("Montserrat-Medium", "Montserrat-Medium.ttf")
_font("Montserrat-SemiBold", "Montserrat-SemiBold.ttf")
_font("Montserrat-Bold", "Montserrat-Bold.ttf")
_font("Montserrat-ExtraBold", "Montserrat-ExtraBold.ttf")
_font("Montserrat-Italic", "Montserrat-Italic.ttf")
_font("Montserrat-BoldItalic", "Montserrat-BoldItalic.ttf")
_font("Montserrat-SemiBoldItalic", "Montserrat-SemiBoldItalic.ttf")
pdfmetrics.registerFontFamily("Montserrat", normal="Montserrat", bold="Montserrat-Bold",
                              italic="Montserrat-Italic", boldItalic="Montserrat-BoldItalic")
pdfmetrics.registerFontFamily("Montserrat-SemiBold", normal="Montserrat-SemiBold",
                              bold="Montserrat-Bold", italic="Montserrat-SemiBoldItalic",
                              boldItalic="Montserrat-BoldItalic")

def S(name, **kw):
    base = dict(fontName="Montserrat", fontSize=9.5, leading=14.5, textColor=INK,
                alignment=TA_JUSTIFY, spaceAfter=5)
    base.update(kw)
    return ParagraphStyle(name, **base)

# Styles (noms H1/H2/H3 utilises pour le sommaire automatique)
stH1 = S("H1", fontName="Montserrat-Bold", fontSize=14.5, leading=18, textColor=NAVY,
         spaceBefore=16, spaceAfter=4, alignment=TA_LEFT, keepWithNext=1)
stH2 = S("H2", fontName="Montserrat-SemiBold", fontSize=11.5, leading=15, textColor=NAVY_MID,
         spaceBefore=11, spaceAfter=4, alignment=TA_LEFT, keepWithNext=1)
stH3 = S("H3", fontName="Montserrat-Bold", fontSize=10, leading=13.5, textColor=NAVY,
         spaceBefore=8, spaceAfter=3, alignment=TA_LEFT, keepWithNext=1)
stBody = S("Body")
stBodySmall = S("BodySmall", fontSize=9, leading=13.5)
stBullet = S("Bullet", leftIndent=15, firstLineIndent=0, bulletIndent=5, spaceAfter=3, alignment=TA_LEFT)
stCell = S("Cell", fontSize=8.8, leading=12.5, alignment=TA_LEFT, spaceAfter=0)
stCellSmall = S("CellSmall", fontSize=8.3, leading=11.5, alignment=TA_LEFT, spaceAfter=0)
stCellH = S("CellH", fontName="Montserrat-Bold", fontSize=8.8, leading=12, textColor=white,
            alignment=TA_LEFT, spaceAfter=0)
stCaption = S("Caption", fontName="Montserrat-Italic", fontSize=8, leading=11,
              textColor=GRAY_TEXT, alignment=TA_CENTER, spaceBefore=3, spaceAfter=6)
stEncadreTitle = S("EncadreTitle", fontName="Montserrat-Bold", fontSize=9.5, leading=13,
                   textColor=NAVY, alignment=TA_LEFT, spaceAfter=3)
stEncadre = S("Encadre", fontSize=9.2, leading=13.8, alignment=TA_LEFT, spaceAfter=3)
stTOC1 = S("TOC1", fontName="Montserrat-Bold", fontSize=9.8, leading=13.6, textColor=NAVY,
           leftIndent=0, firstLineIndent=0, spaceAfter=0, spaceBefore=0)
stTOC2 = S("TOC2", fontName="Montserrat", fontSize=8.8, leading=11.3, textColor=INK_SOFT, leftIndent=14, spaceAfter=0, spaceBefore=0)

def H1(text, toc=True):
    return Paragraph(text, stH1)
def H2(text):
    return Paragraph(text, stH2)
def H3(text):
    return Paragraph(text, stH3)
def P(text, style=stBody):
    return Paragraph(text, style)
def Bullets(items, style=stBullet):
    return [Paragraph(f'<bullet><font color="#0F7A38">•</font></bullet>{it}', style) for it in items]
def NumList(items, start=1):
    out = []
    for i, it in enumerate(items, start=start):
        out.append(Paragraph(f'<b>{i}.</b>&nbsp;&nbsp;{it}', stBullet))
    return out
def Rule(color=GREEN, width="100%", thickness=1.2, spaceAfter=8, spaceBefore=0):
    return HRFlowable(width=width, thickness=thickness, color=color,
                      spaceAfter=spaceAfter, spaceBefore=spaceBefore, hAlign="LEFT")
def SpacerH(h):
    return Spacer(1, h)

def Encadre(title, items, variant="green"):
    """Encadre sobre. variant: green (demande/point cle) ou navy (transparence)."""
    bg = GREEN_PALE if variant == "green" else GRAY_BG
    accent = GREEN if variant == "green" else NAVY
    inner = []
    if title:
        inner.append(Paragraph(title, stEncadreTitle))
    if isinstance(items, str):
        items = [items]
    for it in items:
        if isinstance(it, str) and it.startswith("• "):
            inner.append(Paragraph(f'<bullet><font color="#0F7A38">•</font></bullet>{it[2:]}',
                                   S("EncB", parent=stEncadre, leftIndent=13, bulletIndent=3, spaceAfter=2)))
        else:
            inner.append(Paragraph(it, stEncadre))
    t = Table([[inner]], colWidths=[499])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.6, GRAY_LINE),
        ("LINEBELOW", (0, 0), (-1, -1), 0, white),
        ("LINEBEFORE", (0, 0), (0, -1), 3, accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return [t, Spacer(1, 8)]

def DataTable(headers, rows, col_widths, header_bg=NAVY, font_small=False):
    cs = stCellSmall if font_small else stCell
    data = [[Paragraph(h, stCellH) for h in headers]]
    for r in rows:
        data.append([Paragraph(c, cs) if isinstance(c, str) else c for c in r])
    t = Table(data, colWidths=col_widths, repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
        ("BOX", (0, 0), (-1, -1), 0.7, NAVY),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, GRAY_LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, HexColor("#F2F6F8")]),
    ]
    t.setStyle(TableStyle(style))
    return t

class DossierDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style = flowable.style.name
            if style == "H1":
                text = flowable.getPlainText()
                self.notify("TOCEntry", (0, text, self.page))
                n = getattr(self, "_bm_counter", 0) + 1
                self._bm_counter = n
                key = f"h1-{n}"
                try:
                    self.canv.bookmarkPage(key)
                    self.canv.addOutlineEntry(text, key, 0, 0)
                except Exception:
                    pass
            elif style == "H2":
                text = flowable.getPlainText()
                self.notify("TOCEntry", (1, text, self.page))

# --- Dessin des pages ---
def _logo_lockup(c, x, y, h=26):
    """Petit logo T + TERAVION en tete de page interieure. x,y = coin bas-gauche de la zone."""
    img_path = os.path.join(BASE, "assets", "logo_T.png")
    w = h * (273 / 238)
    c.drawImage(img_path, x, y, width=w, height=h, mask="auto", preserveAspectRatio=True)
    c.setFont("Montserrat-ExtraBold", 11)
    c.setFillColor(NAVY)
    c.drawString(x + w + 7, y + h - 15, "TERAVION")
    c.setFont("Montserrat", 5.2)
    c.setFillColor(GRAY_TEXT)
    c.drawString(x + w + 8, y + 5, "VALORISATION INDUSTRIELLE & ÉCONOMIE CIRCULAIRE")
    return x + w + 7

def on_cover(c, doc):
    c.saveState()
    # fond blanc
    c.setFillColor(white); c.rect(0, 0, PW, PH, stroke=0, fill=1)
    # liseres superieurs
    c.setFillColor(NAVY_DARK); c.rect(0, PH - 10, PW * 0.62, 10, stroke=0, fill=1)
    c.setFillColor(GREEN); c.rect(PW * 0.62, PH - 10, PW * 0.38, 10, stroke=0, fill=1)
    # bandeau bas marine avec vague verte
    band_h = 148
    c.setFillColor(GREEN)
    p = c.beginPath()
    p.moveTo(0, band_h - 16)
    p.curveTo(PW * 0.25, band_h + 14, PW * 0.42, band_h - 30, PW * 0.62, band_h - 8)
    p.curveTo(PW * 0.80, band_h + 10, PW * 0.90, band_h - 22, PW, band_h - 6)
    p.lineTo(PW, 0); p.lineTo(0, 0); p.close()
    c.setFillColor(NAVY_DARK); c.drawPath(p, stroke=0, fill=1)
    # filet vert sur la vague
    c.setStrokeColor(GREEN_LIGHT); c.setLineWidth(2.2)
    p2 = c.beginPath()
    p2.moveTo(0, band_h - 16)
    p2.curveTo(PW * 0.25, band_h + 14, PW * 0.42, band_h - 30, PW * 0.62, band_h - 8)
    p2.curveTo(PW * 0.80, band_h + 10, PW * 0.90, band_h - 22, PW, band_h - 6)
    c.drawPath(p2, stroke=1, fill=0)
    # textes du bandeau
    c.setFillColor(white)
    c.setFont("Montserrat-Bold", 9.5)
    c.drawString(48, band_h - 54, PORTEUR)
    c.setFont("Montserrat", 8.5)
    c.setFillColor(HexColor("#C7D6DE"))
    c.drawString(48, band_h - 70, "Porteur du projet TERAVION")
    c.setFillColor(white)
    c.setFont("Montserrat", 9)
    c.drawString(48, band_h - 90, f"{EMAIL}   •   {TEL}")
    c.drawString(48, band_h - 108, "Ouled Hamdane, province d'El Jadida — Maroc")
    c.setFont("Montserrat-SemiBoldItalic", 11.5)
    c.setFillColor(HexColor("#BFE3C8"))
    c.drawRightString(PW - 48, band_h - 92, SLOGAN)
    c.setFont("Montserrat", 7.5)
    c.setFillColor(HexColor("#9FB6C0"))
    c.drawRightString(PW - 48, band_h - 126, "Document préparé pour dépôt institutionnel  •  Décembre 2026")
    c.restoreState()

def make_body_painter(org_label, org_short):
    def on_body(c, doc):
        c.saveState()
        # en-tete
        _logo_lockup(c, 48, PH - 46, h=28)
        c.setFont("Montserrat-SemiBold", 7.5)
        c.setFillColor(GRAY_TEXT)
        c.drawRightString(PW - 48, PH - 30, org_label.upper())
        c.setStrokeColor(GRAY_LINE); c.setLineWidth(0.7)
        c.line(48, PH - 54, PW - 48, PH - 54)
        c.setStrokeColor(GREEN); c.setLineWidth(1.6)
        c.line(48, PH - 54, 48 + 92, PH - 54)
        # pied de page
        c.setStrokeColor(GRAY_LINE); c.setLineWidth(0.5)
        c.line(48, 44, PW - 48, 44)
        c.setFont("Montserrat", 7)
        c.setFillColor(GRAY_TEXT)
        c.drawString(48, 32, f"TERAVION — {SLOGAN}")
        c.drawCentredString(PW / 2, 32, EMAIL)
        c.setFont("Montserrat-Bold", 8)
        c.setFillColor(NAVY)
        c.drawRightString(PW - 48, 32, f"{doc.page}")
        c.restoreState()
    return on_body

def on_letter(c, doc):
    c.saveState()
    c.setStrokeColor(GRAY_LINE); c.setLineWidth(0.5)
    c.line(48, 44, PW - 48, 44)
    c.setFont("Montserrat", 7)
    c.setFillColor(GRAY_TEXT)
    c.drawString(48, 32, f"TERAVION — {PORTEUR} — {EMAIL} — {TEL}")
    c.restoreState()

def build_doc(path, org_label, org_short, story):
    doc = DossierDoc(path, pagesize=A4,
                     leftMargin=48, rightMargin=48, topMargin=64, bottomMargin=58,
                     title=f"TERAVION — Dossier institutionnel {org_short}",
                     author=PORTEUR, subject="Projet TERAVION — tri et valorisation des dechets solides")
    cover_frame = Frame(48, 178, PW - 96, PH - 178 - 58, id="cover", leftPadding=0, rightPadding=0,
                        topPadding=0, bottomPadding=0)
    body_frame = Frame(48, 58, PW - 96, PH - 64 - 58, id="body", leftPadding=0, rightPadding=0,
                       topPadding=0, bottomPadding=0)
    letter_frame = Frame(48, 58, PW - 96, PH - 48 - 58, id="letter", leftPadding=0, rightPadding=0,
                         topPadding=0, bottomPadding=0)
    doc.addPageTemplates([
        PageTemplate(id="Cover", frames=[cover_frame], onPage=on_cover),
        PageTemplate(id="Body", frames=[body_frame], onPage=make_body_painter(org_label, org_short)),
        PageTemplate(id="Letter", frames=[letter_frame], onPage=on_letter),
    ])
    doc.multiBuild(story)
    return doc
