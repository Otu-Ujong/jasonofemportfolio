#!/usr/bin/env python3
"""Jason Ofem — graphic CV: dark sidebar, portrait, teal accent. Selectable text."""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

for w in (400, 500, 600, 700):
    pdfmetrics.registerFont(TTFont(f"Inter-{w}", f"/home/user/jasonofemportfolio/.fonts/Inter-{w}.ttf"))
F, FM, FS, FB = "Inter-400", "Inter-500", "Inter-600", "Inter-700"

NAVY   = HexColor("#0E1620")
NAVY2  = HexColor("#111C28")
WHITE  = HexColor("#FFFFFF")
INK    = HexColor("#101820")
BODY   = HexColor("#2B3440")
MUTED  = HexColor("#6B7684")
SIDE_M = HexColor("#8C9BAB")
TEAL   = HexColor("#12A594")
TEAL_L = HexColor("#5CC9BB")
HAIR   = HexColor("#DFE4EA")
SIDE_H = HexColor("#25323F")
CHIP   = HexColor("#C9D4DF")

W, H = A4
SB = 196          # sidebar width
PX = SB + 26      # content x
PR = W - 34       # content right
CW = PR - PX

c = canvas.Canvas("/home/user/jasonofemportfolio/work/Jason-Ofem-CV.pdf", pagesize=A4)
c.setTitle("Jason Ofem — Graphic & UI/UX Designer CV")
c.setAuthor("Jason Otu Ofem")
c.setSubject("Curriculum Vitae")
c.setKeywords("graphic design, UI/UX, brand identity, remote designer")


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


def side_label(text, y, x=22, width=SB - 40):
    c.setFont(FB, 6.9)
    c.setFillColor(TEAL_L)
    c.drawString(x, y, " ".join(text.upper()))
    c.setStrokeColor(SIDE_H)
    c.setLineWidth(0.6)
    c.line(x, y - 5.5, x + width, y - 5.5)
    return y - 15


def main_label(text, y):
    c.setFont(FB, 7.0)
    c.setFillColor(TEAL)
    c.drawString(PX, y, " ".join(text.upper()))
    return y


def dot(x, y, r=1.7, color=TEAL):
    c.setFillColor(color)
    c.circle(x, y, r, stroke=0, fill=1)


def chip(text, x, y):
    c.setFont(FM, 6.7)
    wtxt = pdfmetrics.stringWidth(text, FM, 6.7)
    w = wtxt + 12
    c.setFillColor(HexColor("#1B2836"))
    c.roundRect(x, y, w, 13, 3.2, stroke=0, fill=1)
    c.setFillColor(CHIP)
    c.drawString(x + 6, y + 4.0, text)
    return x + w + 5


def chip_row(items, x, y, maxw):
    cx, cy = x, y
    for it in items:
        c.setFont(FM, 6.7)
        w = pdfmetrics.stringWidth(it, FM, 6.7) + 12
        if cx + w > x + maxw:
            cx, cy = x, cy - 17
        cx = chip(it, cx, cy)
    return cy - 17


# ================= SIDEBAR =================
c.setFillColor(NAVY)
c.rect(0, 0, SB, H, stroke=0, fill=1)

# portrait
cx0, cy0, D = SB / 2, H - 116, 108
c.saveState()
p = c.beginPath()
p.circle(cx0, cy0, D / 2)
c.clipPath(p, stroke=0, fill=0)
c.drawImage(".cvassets/portrait-source.png", cx0 - D / 2, cy0 - D / 2, D, D, mask=None)
c.restoreState()
c.setStrokeColor(TEAL)
c.setLineWidth(1.4)
c.circle(cx0, cy0, D / 2 + 3.5, stroke=1, fill=0)

c.setFont(FB, 15.5)
c.setFillColor(WHITE)
nm = "Jason Ofem"
c.drawString(cx0 - pdfmetrics.stringWidth(nm, FB, 15.5) / 2, H - 190, nm)

c.setFont(FM, 7.0)
c.setFillColor(SIDE_M)
sub = " ".join("GRAPHIC & UI/UX DESIGNER")
c.drawString(cx0 - pdfmetrics.stringWidth(sub, FM, 7.0) / 2, H - 204, sub)

c.setFont(F, 6.8)
c.setFillColor(HexColor("#63727F"))
legal = "Jason Otu Ofem"
c.drawString(cx0 - pdfmetrics.stringWidth(legal, F, 6.8) / 2, H - 215, legal)

# availability pill
py = H - 238
pill_w = 132
c.setFillColor(HexColor("#122A2C"))
c.setStrokeColor(HexColor("#1E4A48"))
c.setLineWidth(0.7)
c.roundRect(cx0 - pill_w / 2, py, pill_w, 19, 9.5, stroke=1, fill=1)
dot(cx0 - pill_w / 2 + 15, py + 9.5, 2.4, HexColor("#2DC7A8"))
c.setFont(FM, 6.7)
c.setFillColor(HexColor("#7FD9C8"))
c.drawString(cx0 - pill_w / 2 + 24, py + 6.6, "OPEN TO REMOTE WORK")

y = H - 268

# contact
y = side_label("Contact", y)
for lab, val in [
    ("EMAIL", "jasonofem79@gmail.com"),
    ("PHONE", "+234 913 1556 692"),
    ("BASE", "Lagos, Nigeria · GMT+1"),
    ("PORTFOLIO", "jasonofemportfolio.vercel.app"),
]:
    c.setFont(FM, 6.3)
    c.setFillColor(HexColor("#5F7181"))
    c.drawString(22, y, " ".join(lab))
    y -= 9.4
    c.setFont(F, 7.5)
    c.setFillColor(HexColor("#C4D0DB"))
    for line in wrap(val, F, 7.5, SB - 40):
        c.drawString(22, y, line)
        y -= 9.8
    y -= 6.5

y -= 6
# toolkit
y = side_label("Toolkit", y)
for lab, items in [
    ("DESIGN", ["Figma", "Photoshop", "Illustrator"]),
    ("BUILD", ["Tailwind", "Next.js", "HTML / CSS"]),
    ("WORKFLOW", ["Notion", "Slack", "CapCut"]),
]:
    c.setFont(FM, 6.3)
    c.setFillColor(HexColor("#5F7181"))
    c.drawString(22, y, " ".join(lab))
    y -= 12.5
    y = chip_row(items, 22, y, SB - 40)
    y -= 3

y -= 8
# strengths
y = side_label("Strengths", y)
y = chip_row(["UX research", "Prototyping", "Design systems",
              "Brand identity", "CRO", "Video"], 22, y, SB - 40)

y -= 8
y = side_label("Languages", y)
c.setFont(FM, 7.6)
c.setFillColor(HexColor("#D7E0E8"))
c.drawString(22, y, "English — fluent")
c.setFont(F, 7.0)
c.setFillColor(HexColor("#7C8B9A"))
c.drawString(22, y - 10.5, "Written & spoken, client-facing")

# education pinned near bottom
ey = 100
ey = side_label("Education", ey)
c.setFont(F, 6.8)
c.setFillColor(HexColor("#5F7181"))
c.drawString(22, ey, "2020 · Lagos, Nigeria")
c.setFont(FM, 7.5)
c.setFillColor(HexColor("#C4D0DB"))
c.drawString(22, ey - 11, "Iganmu Senior High School")
c.setFont(F, 7.0)
c.setFillColor(HexColor("#7C8B9A"))
c.drawString(22, ey - 21, "NECO · Senior Secondary Certificate")

# ================= MAIN =================
y = H - 52

main_label("Profile", y)
y -= 14
c.setFont(FB, 15.5)
c.setFillColor(INK)
c.drawString(PX, y, "I design brand and product experiences")
c.setFillColor(TEAL)
c.drawString(PX + pdfmetrics.stringWidth("I design brand and product ", FB, 15.5), y,
             "that convert.")
y -= 21
y = para(
    "Multidisciplinary graphic and UI/UX designer with five years across brand identity, "
    "campaign creative and digital product design. I move comfortably between day-to-day "
    "marketing creative and end-to-end interface work — from first wireframe to a shipped, "
    "polished page — and bring a commercial, detail-led approach to every brief.",
    PX, y, CW, size=8.5, leading=12.3,
)

# stats
y -= 12
stats = [("5+", "YEARS DESIGNING"), ("100+", "DESIGNS DELIVERED"), ("6", "BRANDS SERVED")]
sw = (CW - 2 * 8) / 3
for i, (num, lab) in enumerate(stats):
    sx = PX + i * (sw + 8)
    c.setFillColor(HexColor("#F3F5F7"))
    c.roundRect(sx, y - 34, sw, 34, 5, stroke=0, fill=1)
    c.setFont(FB, 14)
    c.setFillColor(INK)
    c.drawString(sx + 9, y - 17, num)
    c.setFont(FM, 5.9)
    c.setFillColor(MUTED)
    c.drawString(sx + 9, y - 28, " ".join(lab))
y -= 50

# experience
main_label("Experience", y)
y -= 16

jobs = [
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

for i, (title, org, date, bl) in enumerate(jobs):
    dot(PX + 2.2, y + 2.4, 2.1)
    c.setFont(FB, 9.6)
    c.setFillColor(INK)
    c.drawString(PX + 12, y, title)
    c.setFont(FM, 6.2)
    c.setFillColor(TEAL)
    c.drawString(PR - pdfmetrics.stringWidth(" ".join(date), FM, 6.2), y + 0.6, " ".join(date))

    c.setFont(F, 8.0)
    c.setFillColor(MUTED)
    c.drawString(PX + 12, y - 11, org)

    yy = y - 23
    for b in bl:
        c.setStrokeColor(HexColor("#C7CFD8"))
        c.setLineWidth(0.7)
        c.line(PX + 9, yy + 2.6, PX + 15, yy + 2.6)
        yy = para(b, PX + 20, yy, CW - 20, size=8.0, leading=11.4)
    y = yy - 10

# portfolio strip
y -= 2
c.setStrokeColor(HAIR)
c.setLineWidth(0.7)
c.line(PX, y + 4, PR, y + 4)
c.setFont(FB, 6.9)
c.setFillColor(TEAL)
c.drawString(PX, y - 9, " ".join("SELECTED WORK"))
c.setFont(F, 7.8)
c.setFillColor(MUTED)
c.drawString(PX + 74, y - 9, "Brand identity, campaign creative and UI/UX — jasonofemportfolio.vercel.app")

c.save()
print("written")
