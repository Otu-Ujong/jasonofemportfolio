#!/usr/bin/env python3
"""
Jason Ofem — CV generator (DRAFT ONLY).

NOTE: This does NOT write the live CV. work/Jason-Ofem-CV.pdf is the
user's own resume, uploaded manually and managed by hand. This script
writes .cvassets/generated-draft.pdf for experimentation only, so it can
never clobber the live file.

Jason Ofem — CV generator.
Single A4 page, dark sidebar, teal accent. All text selectable (ATS-safe).
Layout flows downward and checks for overflow instead of hardcoding positions.
Run: python3 build-cv.py
"""
import os
try:
    import pymupdf
except ImportError:
    pymupdf = None
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

ROOT = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(ROOT, ".fonts")
OUT = os.path.join(ROOT, ".cvassets", "generated-draft.pdf")
PORTRAIT = os.path.join(ROOT, ".cvassets", "portrait-source.png")
RESUME = "/tmp/arena-coding-uploads/Jason_Ofem_Resume.pdf"

for w in (400, 500, 600, 700):
    pdfmetrics.registerFont(TTFont(f"Inter-{w}", os.path.join(FONTS, f"Inter-{w}.ttf")))
F, FM, FS, FB = "Inter-400", "Inter-500", "Inter-600", "Inter-700"

NAVY, WHITE = HexColor("#0E1620"), HexColor("#FFFFFF")
INK, BODY, MUTED = HexColor("#101820"), HexColor("#2B3440"), HexColor("#6B7684")
SIDE_M, TEAL, TEAL_L = HexColor("#8C9BAB"), HexColor("#12A594"), HexColor("#5CC9BB")
HAIR, SIDE_H, CHIP = HexColor("#DFE4EA"), HexColor("#25323F"), HexColor("#C9D4DF")
CHIPBG, FAINT = HexColor("#1B2836"), HexColor("#5F7181")

W, H = A4
SB = 196                      # sidebar width
PX = SB + 26                  # content left
PR = W - 34                   # content right
CW = PR - PX
BOTTOM_LIMIT = 96             # content must not cross this


def ensure_portrait():
    if os.path.exists(PORTRAIT):
        return
    if pymupdf is None:
        raise SystemExit("portrait missing and pymupdf not installed: pip install pymupdf")
    os.makedirs(os.path.dirname(PORTRAIT), exist_ok=True)
    d = pymupdf.open(RESUME)
    pix = pymupdf.Pixmap(d, d[0].get_images(full=True)[0][0])
    if pix.n - pix.alpha >= 4:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    pix.save(PORTRAIT)


c = canvas.Canvas(OUT, pagesize=A4)
c.setTitle("Jason Ofem — Graphic & UI/UX Designer CV")
c.setAuthor("Jason Otu Ofem")
c.setSubject("Curriculum Vitae")
c.setKeywords("graphic design, UI/UX, brand identity, remote designer")

_warnings = []


def check(where, y, limit=BOTTOM_LIMIT):
    if y < limit:
        _warnings.append(f"{where} overflows to y={y:.1f} (limit {limit})")


def wrap(text, font, size, width):
    out, cur = [], ""
    for w in text.split():
        t = f"{cur} {w}".strip()
        if pdfmetrics.stringWidth(t, font, size) <= width:
            cur = t
        else:
            if cur:
                out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


def para(text, x, y, width, font=F, size=8.6, leading=12.2, color=BODY):
    c.setFont(font, size)
    c.setFillColor(color)
    for line in wrap(text, font, size, width):
        c.drawString(x, y, line)
        y -= leading
    return y


def side_label(text, y, width=SB - 40):
    c.setFont(FB, 7.4)
    c.setFillColor(TEAL_L)
    c.drawString(22, y, text.upper())
    c.setStrokeColor(SIDE_H)
    c.setLineWidth(0.6)
    c.line(22, y - 5.5, 22 + width, y - 5.5)
    return y - 15


def main_label(text, y):
    c.setFont(FB, 7.4)
    c.setFillColor(TEAL)
    c.drawString(PX, y, text.upper())
    return y


def dot(x, y, r=2.1):
    c.setFillColor(TEAL)
    c.circle(x, y, r, stroke=0, fill=1)


CHIP_SIZE, CHIP_PAD, CHIP_GAP = 6.4, 5.5, 4.5


def chip(text, x, y):
    c.setFont(FM, CHIP_SIZE)
    w = pdfmetrics.stringWidth(text, FM, CHIP_SIZE) + CHIP_PAD * 2
    c.setFillColor(CHIPBG)
    c.roundRect(x, y, w, 12.5, 3.2, stroke=0, fill=1)
    c.setFillColor(CHIP)
    c.drawString(x + CHIP_PAD, y + 3.7, text)
    return w


def chip_row(items, x, y, maxw, label_size=CHIP_SIZE):
    """Wrap chips within maxw. Returns y of the next free row."""
    cx = x
    for it in items:
        c.setFont(FM, label_size)
        w = pdfmetrics.stringWidth(it, FM, label_size) + CHIP_PAD * 2
        if cx + w > x + maxw and cx > x:
            cx = x
            y -= 16.5
        chip(it, cx, y)
        cx += w + CHIP_GAP
    return y - 16.5


# ---------------------------------------------------------------- portrait
ensure_portrait()

c.setFillColor(NAVY)
c.rect(0, 0, SB, H, stroke=0, fill=1)

cx0, cy0, D = SB / 2, H - 116, 108
c.saveState()
p = c.beginPath()
p.circle(cx0, cy0, D / 2)
c.clipPath(p, stroke=0, fill=0)
c.drawImage(PORTRAIT, cx0 - D / 2, cy0 - D / 2, D, D, mask=None)
c.restoreState()
c.setStrokeColor(TEAL)
c.setLineWidth(1.4)
c.circle(cx0, cy0, D / 2 + 3.5, stroke=1, fill=0)

c.setFont(FB, 15.5)
c.setFillColor(WHITE)
c.drawString(cx0 - pdfmetrics.stringWidth("Jason Ofem", FB, 15.5) / 2, H - 190, "Jason Ofem")

c.setFont(FM, 7.0)
c.setFillColor(SIDE_M)
sub = " ".join("GRAPHIC & UI/UX DESIGNER")
c.drawString(cx0 - pdfmetrics.stringWidth(sub, FM, 7.0) / 2, H - 204, sub)

c.setFont(F, 6.8)
c.setFillColor(HexColor("#63727F"))
c.drawString(cx0 - pdfmetrics.stringWidth("Jason Otu Ofem", F, 6.8) / 2, H - 215, "Jason Otu Ofem")

py, pw = H - 238, 132
c.setFillColor(HexColor("#122A2C"))
c.setStrokeColor(HexColor("#1E4A48"))
c.setLineWidth(0.7)
c.roundRect(cx0 - pw / 2, py, pw, 19, 9.5, stroke=1, fill=1)
c.setFillColor(HexColor("#2DC7A8"))
c.circle(cx0 - pw / 2 + 15, py + 9.5, 2.4, stroke=0, fill=1)
c.setFont(FM, 6.7)
c.setFillColor(HexColor("#7FD9C8"))
c.drawString(cx0 - pw / 2 + 24, py + 6.6, "OPEN TO REMOTE WORK")

y = H - 268

# ---------------------------------------------------------------- sidebar
y = side_label("Contact", y)
for lab, val in [
    ("EMAIL", "jasonofem79@gmail.com"),
    ("PHONE", "+234 913 1556 692"),
    ("BASE", "Lagos, Nigeria · GMT+1"),
    ("PORTFOLIO", "jasonofemportfolio.vercel.app"),
]:
    c.setFont(FM, 6.3)
    c.setFillColor(FAINT)
    c.drawString(22, y, " ".join(lab))
    y -= 9.4
    y = para(val, 22, y, SB - 40, size=7.5, leading=9.8, color=HexColor("#C4D0DB"))
    y -= 6.5

y -= 6
y = side_label("Toolkit", y)
for lab, items in [
    ("DESIGN", ["Figma", "Photoshop", "Illustrator"]),
    ("BUILD", ["Tailwind", "Next.js", "HTML/CSS"]),
    ("WORKFLOW", ["Notion", "Slack", "CapCut"]),
]:
    c.setFont(FM, 6.3)
    c.setFillColor(FAINT)
    c.drawString(22, y, " ".join(lab))
    y -= 13
    y = chip_row(items, 22, y, SB - 38)
    y -= 9

y -= 6
y = side_label("Strengths", y)
y = chip_row(["UX research", "Prototyping", "Design systems", "Brand identity", "CRO"],
             22, y, SB - 38)
check("sidebar", y)

# education anchored, guaranteed clear of the strengths block
ey = min(140, y - 26)
side_label("Education", ey)
c.setFont(F, 6.8)
c.setFillColor(FAINT)
c.drawString(22, ey - 15, "2020 · Lagos, Nigeria")
c.setFont(FM, 7.5)
c.setFillColor(HexColor("#C4D0DB"))
c.drawString(22, ey - 26, "Iganmu Senior High School")
c.setFont(F, 7.0)
c.setFillColor(HexColor("#7C8B9A"))
c.drawString(22, ey - 36, "NECO · Senior Secondary Certificate")

# ---------------------------------------------------------------- main
y = H - 52
main_label("Profile", y)
y -= 32

c.setFont(FB, 15.2)
c.setFillColor(INK)
c.drawString(PX, y, "I design brand and product")
c.drawString(PX, y - 18.5, "experiences ")
c.setFillColor(TEAL)
c.drawString(PX + pdfmetrics.stringWidth("experiences ", FB, 15.2), y - 18.5, "that convert.")

y = para(
    "Multidisciplinary graphic and UI/UX designer with five years across brand identity, "
    "campaign creative and digital product design. I move comfortably between day-to-day "
    "marketing creative and end-to-end interface work — from first wireframe to a shipped, "
    "polished page — and bring a commercial, detail-led approach to every brief.",
    PX, y - 38, CW, size=8.5, leading=12.3,
)

y -= 14
sw = (CW - 2 * 8) / 3
for i, (num, lab) in enumerate([("5+", "YEARS DESIGNING"),
                                ("100+", "DESIGNS DELIVERED"),
                                ("6", "BRANDS SERVED")]):
    sx = PX + i * (sw + 8)
    c.setFillColor(HexColor("#F3F5F7"))
    c.roundRect(sx, y - 34, sw, 34, 5, stroke=0, fill=1)
    c.setFont(FB, 14)
    c.setFillColor(INK)
    c.drawString(sx + 9, y - 17, num)
    c.setFont(FM, 5.9)
    c.setFillColor(MUTED)
    c.drawString(sx + 9, y - 28, " ".join(lab))
y -= 54

main_label("Experience", y)
y -= 17

JOBS = [
    ("Graphic Designer & Social Media Designer", "Store234  ·  Remote", "PRESENT", [
        "Design product flyers, promo posts and monthly campaign creative for an online grocery marketplace.",
        "Own the brand\u2019s Instagram design output, holding a consistent visual identity across every campaign.",
    ]),
    ("Graphic Designer", "The Evolving Digitals  ·  Remote", "PRESENT", [
        "Produce social campaign and awareness creative for a social media management team.",
        "Design new-month, national-day and brand-growth campaigns from concept to final artwork.",
    ]),
    ("Remote Graphic Designer", "ATB Global Creation Nig. Ltd", "2024 — PRESENT", [
        "Deliver branding, marketing and digital design for client accounts, fully remotely.",
        "Design logos, promotional assets and digital content built to support campaign objectives.",
    ]),
    ("Graphic Designer & Education Consultant", "OLTAD Options Education", "2025 — PRESENT", [
        "Design flyers, posters and presentations promoting the organisation\u2019s educational services.",
        "Build outreach decks and reports, and advise students and parents on academic pathways.",
    ]),
    ("Graphic Designer", "Granduer Tech and IT Service", "2023 — 2024", [
        "Designed promotional materials, brand assets and social graphics for client products.",
        "Supported UI/UX on client websites and apps, and prepared files for development handoff.",
    ]),
    ("Graphic Designer & Video Editor", "Independent  ·  Remote", "2021 — PRESENT", [
        "Designed logos, flyers, posters and complete brand kits for individuals and SMEs.",
        "Edited social and promotional video in CapCut; built a portfolio of sites and an app prototype.",
    ]),
]

for i, (title, org, date, bls) in enumerate(JOBS):
    dot(PX + 2.2, y + 2.4)

    c.setFont(FB, 9.6)
    c.setFillColor(INK)
    # keep the title clear of the right-aligned date
    date_txt = date
    c.setFont(FM, 6.2)
    dw = pdfmetrics.stringWidth(date_txt, FM, 6.2)
    max_title_w = CW - dw - 60
    title_lines = wrap(title, FB, 9.6, max_title_w)
    c.setFont(FB, 9.6)
    c.setFillColor(INK)
    for line in title_lines:
        c.drawString(PX + 12, y, line)
        y -= 11.5
    c.setFont(FM, 6.2)
    c.setFillColor(TEAL)
    c.drawString(PR - dw, y + 11.5 + 0.6, date_txt)

    c.setFont(F, 8.0)
    c.setFillColor(MUTED)
    c.drawString(PX + 12, y, org)
    y -= 11.5

    for b in bls:
        c.setStrokeColor(HexColor("#C7CFD8"))
        c.setLineWidth(0.7)
        c.line(PX + 9, y + 2.6, PX + 15, y + 2.6)
        y = para(b, PX + 20, y, CW - 20, size=8.0, leading=11.4)
    y -= 11

check("experience", y)

# ---------------------------------------------------------------- footer
fy = max(y - 6, 74)
if fy < 74:
    _warnings.append("footer pushed to minimum")

lbl = "SELECTED WORK"
c.setStrokeColor(HAIR)
c.setLineWidth(0.7)
c.line(PX, fy + 18, PR, fy + 18)
c.setFont(FB, 6.8)
c.setFillColor(TEAL)
c.drawString(PX, fy + 6, lbl)
off = pdfmetrics.stringWidth(lbl, FB, 6.8) + 11
c.setFont(F, 7.6)
c.setFillColor(MUTED)
c.drawString(PX + off, fy + 6, "Brand identity, campaign creative and UI/UX design.")

c.save()

for w in _warnings:
    print("  ! " + w)
print(f"written -> {OUT}  (content bottom y={y:.1f})")

# NOTE: work/Jason-Ofem-CV.pdf is intentionally NOT generated by this script.
# The user manages that file manually. Running this writes a draft to
# .cvassets/generated-draft.pdf only.
