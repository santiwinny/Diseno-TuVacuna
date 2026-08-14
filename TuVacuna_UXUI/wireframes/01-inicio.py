# -*- coding: utf-8 -*-
"""01 · Inicio (landing) — wireframe desktop 1440."""
import io, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _gen import *

w = WF()
y = 0

# ══ 01 · NAVEGACIÓN ══
w.group("01 Navegación")
w.sectionlabel(46, 1, "NAV")
w.rect(0, 0, W, 88, 0, fill=BG, stroke=None)
w.line(0, 88, W, 88)
w.rect(M, 30, 28, 28, 8, fill=FILL_M, stroke=None)          # isotipo
w.text(M + 40, 49, "TuVacuna", 19, TXT, 700)
for i, (lbl, dx) in enumerate([("Cómo funciona", 0), ("Funciones", 130),
                               ("Progreso", 226), ("Médicos", 310)]):
    w.text(470 + dx, 49, lbl, 13, TXT_2, 500)
w.btn(W - M - 150, 28, 150, 32, "Crear cuenta")
w.note(M, 112, "LOGO + 4 SECCIONES + CTA PRINCIPAL")
w.endg()
y = 88

# ══ 02 · HERO ══
w.group("02 Hero")
w.sectionlabel(y + 60, 2, "HERO")
h_hero = 620
w.rect(0, y, W, h_hero, 0, fill=BG, stroke=None)

cx = M
w.tag(cx, y + 70, "CALENDARIO NACIONAL · 2026")
# titular grande, 3 renglones
w.rect(cx, y + 118, 500, 42, 4, fill=FILL_D, stroke=None)
w.rect(cx, y + 170, 560, 42, 4, fill=FILL_D, stroke=None)
w.rect(cx, y + 222, 400, 42, 4, fill=FILL_D, stroke=None)
w.note(cx + 580, y + 148, "TITULAR · 3 RENGLONES")
# bajada
w.textblock(cx, y + 300, 420, 3)
# botones
w.btn(cx, y + 372, 210, 48, "Empezar mi carnet")
w.btn(cx + 226, y + 372, 180, 48, "Ya tengo cuenta", solid=False)
# métricas
w.line(cx, y + 464, cx + 560, y + 464)
for i, lbl in enumerate(["42", "1.240+", "6 min"]):
    px = cx + i * 190
    w.text(px, y + 502, lbl, 26, TXT, 700)
    w.textline(px, y + 516, 110, 7)
    w.textline(px, y + 528, 80, 7)
w.note(cx, y + 556, "3 MÉTRICAS DE CONFIANZA")

# especímenes (los frascos) + retícula + lectura de datos
w.placeholder(880, y + 60, 150, 330, "FRASCO PRINCIPAL", 10)
w.rect(838, y + 26, 234, 398, 0, fill=None, stroke=NOTE, sw=1)
w.note(838, y + 16, "RETÍCULA DE MEDICIÓN")
w.placeholder(1120, y + 44, 74, 150, "AMPOLLA", 8)
w.placeholder(1108, y + 300, 96, 200, "FRASCO 2", 8)
w.placeholder(640, y + 60, 62, 130, "AMPOLLA", 8)
w.rect(880, y + 440, 60, 20, 4, fill=FILL_D, stroke=None)   # chip 0,5 mL
w.textblock(880, y + 476, 210, 4, 14, .8)
w.note(880, y + 548, "LECTURA DE DATOS · MONO")
w.endg()
y += h_hero

# ══ 03 · TICKER ══
w.group("03 Ticker de vacunas")
w.sectionlabel(y + 24, 3, "TICKER")
w.rect(0, y, W, 52, 0, fill=BOX, stroke=None)
w.line(0, y, W, y); w.line(0, y + 52, W, y + 52)
px = M
for lbl in ["BCG", "HEPATITIS B", "PENTAVALENTE", "ROTAVIRUS", "NEUMOCOCO",
            "TRIPLE VIRAL", "VARICELA", "ANTIGRIPAL", "VPH", "MENINGOCOCO"]:
    w.text(px, y + 31, lbl, 10.5, TXT_2, 500, "start", 1.4)
    px += len(lbl) * 7.4 + 40
w.note(M, y + 74, "MARQUESINA HORIZONTAL EN LOOP")
w.endg()
y += 52

# ══ 04 · PANEL INCLINADO ══
w.group("04 Panel en perspectiva")
w.sectionlabel(y + 70, 4, "PRODUCTO")
h4 = 700
w.rect(0, y, W, h4, 0, fill=BG, stroke=None)
w.text(W / 2, y + 96, "Tu panel, en vivo", 11, NOTE, 600, "middle", 1.6)
w.rect(W / 2 - 300, y + 124, 600, 34, 4, fill=FILL_D, stroke=None)
w.rect(W / 2 - 210, y + 168, 420, 34, 4, fill=FILL_D, stroke=None)
w.textblock(W / 2 - 240, y + 226, 480, 2, 16, .7)
w.placeholder(180, y + 300, 1080, 340, "MOCKUP DEL PANEL · SE ENDEREZA AL SCROLLEAR", 14)
w.note(180, y + 664, "TRANSFORMA CON EL SCROLL (rotateX 20° → 0°)")
w.endg()
y += h4

# ══ 05 · CÓMO FUNCIONA ══
w.group("05 Cómo funciona")
w.sectionlabel(y + 70, 5, "PROCESO")
h5 = 900
w.rect(0, y, W, h5, 0, fill=BOX, stroke=None, )
w.rect(0, y, W, h5, 0, fill="#FAFBFC", stroke=None)
w.line(M, y + 72, M + 56, y + 72, c=NOTE, sw=2)
w.text(M, y + 106, "CÓMO FUNCIONA", 10.5, NOTE, 600, "start", 1.6)
w.rect(M, y + 124, 640, 32, 4, fill=FILL_D, stroke=None)
w.rect(M, y + 164, 380, 32, 4, fill=FILL_D, stroke=None)
w.textline(M, y + 220, 420)

# panel de revelado papel → digital
w.placeholder(290, y + 268, 860, 404, "REVELADO CON EL CURSOR · PAPEL → DIGITAL", 20)
w.rect(650, y + 400, 140, 140, 70, fill=None, stroke=NOTE, sw=1)
w.note(660, y + 690, "EL CURSOR REVELA EL CARNET DIGITAL DEBAJO DEL DE PAPEL")

# 3 pasos
for i, t in enumerate(["01 · CARGA", "02 · ANÁLISIS", "03 · SEGUIMIENTO"]):
    bx = M + i * 420
    w.rect(bx, y + 730, 400, 140, 14)
    w.text(bx + 26, y + 762, t, 10, TXT_2, 600, "start", 1.4)
    w.line(bx + 26, y + 778, bx + 374, y + 778)
    w.rect(bx + 26, y + 796, 150, 15, 3, fill=FILL_D, stroke=None)
    w.textblock(bx + 26, y + 826, 348, 2, 14, .55)
w.endg()
y += h5

# ══ 06 · FUNCIONES ══
w.group("06 Funciones")
w.sectionlabel(y + 70, 6, "FUNCIONES")
h6 = 660
w.rect(0, y, W, h6, 0, fill="#FAFBFC", stroke=None)
w.line(M, y + 60, M + 56, y + 60, c=NOTE, sw=2)
w.text(M, y + 94, "FUNCIONES", 10.5, NOTE, 600, "start", 1.6)
w.rect(M, y + 112, 560, 32, 4, fill=FILL_D, stroke=None)
for r in range(2):
    for c in range(3):
        bx = M + c * 420
        by = y + 190 + r * 230
        w.rect(bx, by, 400, 200, 14)
        w.rect(bx + 24, by + 24, 40, 40, 10, fill=FILL_M, stroke=None)
        w.rect(bx + 24, by + 84, 160, 14, 3, fill=FILL_D, stroke=None)
        w.textblock(bx + 24, by + 114, 348, 2, 14, .7)
        w.tag(bx + 24, by + 156, "TAG")
        w.tag(bx + 96, by + 156, "TAG")
w.note(M, y + 664, "GRILLA 3 × 2 · TARJETA CON ÍCONO, TÍTULO, BAJADA Y ETIQUETAS")
w.endg()
y += h6

# ══ 07 · RACHA ══
w.group("07 Racha / progreso")
w.sectionlabel(y + 60, 7, "ENGANCHE")
h7 = 400
w.rect(0, y, W, h7, 0, fill="#FAFBFC", stroke=None)
w.rect(M, y + 50, CW, 300, 20, fill=BOX, stroke=BOX_ST)
w.rect(M + 50, y + 100, 420, 28, 4, fill=FILL_D, stroke=None)
w.textblock(M + 50, y + 152, 460, 3)
for i in range(4):
    w.tag(M + 50 + i * 150, y + 236, "LOGRO")
w.text(M + 800, y + 152, "128", 54, TXT, 700)
w.text(M + 800, y + 178, "DÍAS SIN DOSIS ATRASADAS", 10, TXT_2, 500, "start", 1.2)
w.rect(M + 800, y + 202, 340, 10, 5, fill=BG, stroke=BOX_ST)
w.rect(M + 800, y + 202, 272, 10, 5, fill=FILL_D, stroke=None)
w.note(M + 800, y + 236, "BARRA DE PROGRESO AL 80 %")
w.endg()
y += h7

# ══ 08 · CIERRE ══
w.group("08 Cierre")
w.sectionlabel(y + 70, 8, "CIERRE")
h8 = 620
w.rect(0, y, W, h8, 0, fill=BOX, stroke=None)
w.line(0, y, W, y)
w.text(W / 2, y + 80, "EMPEZÁ HOY · SON SEIS MINUTOS", 10.5, NOTE, 600, "middle", 1.6)
w.rect(W / 2 - 280, y + 110, 560, 46, 4, fill=FILL_D, stroke=None)
w.rect(W / 2 - 170, y + 166, 340, 46, 4, fill=FILL_D, stroke=None)
w.textblock(W / 2 - 230, y + 244, 460, 2, 16, .75)
w.btn(W / 2 - 230, y + 310, 210, 48, "Crear mi cuenta")
w.btn(W / 2 + 10, y + 310, 190, 48, "Ya tengo cuenta", solid=False)
# eje de vida
w.line(M + 60, y + 452, W - M - 60, y + 452, c=BOX_ST, sw=2)
for i in range(6):
    px = M + 60 + i * ((CW - 120) / 5)
    w.circle(px, y + 452, 5, fill=FILL_D)
    w.textline(px - 40, y + 420, 80, 8)
    w.textline(px - 25, y + 472, 50, 7)
w.note(M + 60, y + 512, "EJE DE VIDA · 6 HITOS DE VACUNACIÓN")
w.endg()
y += h8

# ══ 09 · PIE ══
w.group("09 Pie")
w.sectionlabel(y + 40, 9, "PIE")
h9 = 120
w.rect(0, y, W, h9, 0, fill=BG, stroke=None)
w.line(0, y, W, y)
w.rect(M, y + 44, 24, 24, 7, fill=FILL_M, stroke=None)
w.text(M + 34, y + 61, "TuVacuna", 15, TXT, 700)
w.textblock(W - M - 460, y + 42, 460, 2, 14, .8)
w.endg()
y += h9

svg = w.render(y, "01 Inicio")
save("01-inicio.svg", svg)
print("alto total: %s px" % y)
