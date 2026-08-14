# -*- coding: utf-8 -*-
"""04 · Panel (app, sesión iniciada) — wireframe desktop 1440."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _gen import *

w = WF()

SB = 246                 # ancho del panel lateral
PAD = 40                 # padding del área principal
CX = SB + PAD            # x donde arranca el contenido = 286
CWID = W - CX - PAD      # ancho útil = 1114
GAP = 20
COL_L = int((CWID - GAP) * 1.35 / 2.35)   # columna izquierda
COL_R = CWID - GAP - COL_L                # columna derecha
RX = CX + COL_L + GAP                     # x de la columna derecha

H = 1024          # alto del frame Desktop de Figma


def card(x, y, ww, hh, titulo=None, sub=False):
    w.rect(x, y, ww, hh, 14)
    yy = y + 34
    if titulo:
        w.rect(x + 24, y + 24, len(titulo) * 7.5, 15, 3, fill=FILL_D, stroke=None)
        yy = y + 50
        if sub:
            w.textline(x + 24, y + 50, ww * .55, 8)
            yy = y + 70
    return yy


# ══ 01 · PANEL LATERAL ══
w.group("01 Panel lateral")
w.rect(0, 0, SB, H, 0, fill="#FAFBFC", stroke=None)
w.line(SB, 0, SB, H)
w.rect(24, 30, 26, 26, 8, fill=FILL_M, stroke=None)
w.text(60, 48, "TuVacuna", 16, TXT, 700)

nav = ["Panel", "Mi carnet", "Calendario", "Centros", "Familia", "Asistente"]
for i, item in enumerate(nav):
    ny = 96 + i * 44
    if i == 0:                                    # ítem activo
        w.rect(14, ny - 10, SB - 28, 38, 10, fill=BOX, stroke=BOX_ST)
    w.rect(28, ny, 16, 16, 4, fill=FILL_M, stroke=None)
    w.text(56, ny + 13, item, 13.5, TXT if i == 0 else TXT_2, 600 if i == 0 else 500)
w.note(24, 96 + 6 * 44 + 16, "ÍTEM ACTIVO: FONDO + PESO")

w.line(14, H - 118, SB - 14, H - 118)
w.rect(28, H - 96, 16, 16, 4, fill=FILL_M, stroke=None)
w.text(56, H - 83, "Salir", 13.5, TXT_2, 500)
w.circle(38, H - 46, 17, fill=FILL_M)
w.rect(64, H - 56, 96, 11, 3, fill=FILL_D, stroke=None)
w.textline(64, H - 40, 76, 8)
w.endg()

# ══ 02 · ENCABEZADO ══
w.group("02 Encabezado")
w.sectionlabel(40, 2, "SALUDO")
w.rect(CX, 38, 220, 30, 4, fill=FILL_D, stroke=None)      # "Hola, Sofía"
w.textline(CX, 82, 420, 9)                                 # bajada con el estado
w.btn(W - PAD - 190, 40, 190, 44, "Agendar turno")
w.note(CX, 112, "SALUDO + ESTADO EN UNA LÍNEA + ACCIÓN PRINCIPAL")
w.endg()

# ══ 03 · GRUPO FAMILIAR ══
w.group("03 Grupo familiar")
w.sectionlabel(138, 3, "PERFILES")
px = CX
for i, ancho in enumerate([132, 108, 104]):
    w.rect(px, 132, ancho, 40, 20, fill=(BOX if i == 0 else BG), stroke=BOX_ST)
    w.circle(px + 21, 152, 13, fill=FILL_M)
    w.textline(px + 42, 148, ancho - 60, 8)
    px += ancho + 10
w.rect(px, 132, 150, 40, 20, fill=BG, stroke=BOX_ST, sw=1)
w.text(px + 75, 157, "+  Agregar familiar", 11.5, TXT_2, 500, "middle", .3)
w.note(CX, 194, "SELECTOR DE PERSONA · CAMBIA TODO EL CONTENIDO DE ABAJO")
w.endg()

GY = 212       # arranque de la grilla
GY_GAP = 48    # separación vertical entre tarjetas

# ══ 04 · COBERTURA ══
w.group("04 Cobertura")
w.sectionlabel(GY + 10, 4, "MÉTRICA")
hc = 196
card(CX, GY, COL_L, hc)
# anillo de progreso
cx, cy, r = CX + 90, GY + hc / 2, 52
w.circle(cx, cy, r, fill=None, stroke=BOX_ST, sw=13)
import math
CIRC = 2 * math.pi * r                       # circunferencia real, no estimada
w.parts.append(
    '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="13" '
    'stroke-linecap="round" stroke-dasharray="%.2f %.2f" transform="rotate(-90 %s %s)"/>'
    % (cx, cy, r, FILL_D, CIRC * .80, CIRC, cx, cy))
w.text(cx, cy + 8, "80%", 24, TXT, 700, "middle")
w.rect(CX + 178, GY + 40, 210, 15, 3, fill=FILL_D, stroke=None)
w.textline(CX + 178, GY + 66, 300, 8)
for i, lbl in enumerate(["16 aplicadas", "3 próximas", "1 atrasada"]):
    ly = GY + 98 + i * 24
    w.circle(CX + 184, ly, 5, fill=FILL_M)
    w.text(CX + 198, ly + 4, lbl, 12.5, TXT_2, 500)
w.note(CX, GY + hc + 14, "ANILLO AL 80 % + DESGLOSE EN 3 ESTADOS")
w.endg()

# ══ 05 · QUÉ SIGUE ══
w.group("05 Qué sigue")
QY = GY + hc + GY_GAP
w.sectionlabel(QY + 10, 5, "URGENCIAS")
hq = 316
card(CX, QY, COL_L, hq, "Qué sigue", sub=True)
for i in range(3):
    ry = QY + 96 + i * 62
    w.line(CX + 24, ry - 14, CX + COL_L - 24, ry - 14)
    w.circle(CX + 46, ry + 15, 18, fill=None, stroke=BOX_ST, sw=2)
    w.rect(CX + 76, ry + 5, 176, 12, 3, fill=FILL_D, stroke=None)
    w.textline(CX + 76, ry + 25, 210, 7)
    w.tag(CX + COL_L - 216, ry + 5, "ESTADO", 92)
    w.btn(CX + COL_L - 112, ry + 4, 88, 30, "Agendar", solid=False)
w.line(CX + 24, QY + 268, CX + COL_L - 24, QY + 268)
w.text(CX + 24, QY + 294, "Ver todo el historial", 12.5, TXT_2, 600)
w.note(CX, QY + hq + 14, "ORDENADO POR URGENCIA · ETIQUETA DE ESTADO + ACCIÓN DIRECTA")
w.endg()

# ══ 06 · RACHA ══
w.group("06 Racha")
w.sectionlabel(GY + 10, 6, "ENGANCHE")
hr = 252
w.rect(RX, GY, COL_R, hr, 14, fill=FILL_D, stroke=None)
w.rect(RX + 24, GY + 24, 74, 13, 3, fill="#FFFFFF", stroke=None, op=".55")
w.rect(RX + 24, GY + 48, 150, 8, 4, fill="#FFFFFF", stroke=None, op=".28")
w.text(RX + 24, GY + 110, "128", 44, "#FFFFFF", 700)
w.rect(RX + 24, GY + 126, 130, 8, 4, fill="#FFFFFF", stroke=None, op=".4")
for i in range(7):                                  # los 7 días
    w.rect(RX + 24 + i * ((COL_R - 48) / 7), GY + 158, (COL_R - 48) / 7 - 6, 30, 6,
           fill="#FFFFFF", stroke=None, op=(".5" if i < 6 else ".18"))
w.rect(RX + 24, GY + 206, COL_R - 48, 9, 4, fill="#FFFFFF", stroke=None, op=".2")
w.rect(RX + 24, GY + 206, (COL_R - 48) * .8, 9, 4, fill="#FFFFFF", stroke=None, op=".75")
w.note(RX, GY + hr + 14, "ÚNICA TARJETA OSCURA · ES EL ACENTO DE LA PANTALLA")
w.endg()

# ══ 07 · ASISTENTE ══
w.group("07 Asistente")
AY = GY + hr + GY_GAP
w.sectionlabel(AY + 10, 7, "IA")
ha = 184
card(RX, AY, COL_R, ha, "Asistente", sub=True)
w.rect(RX + 24, AY + 88, COL_R - 48, 46, 23, fill=BG, stroke=BOX_ST)
w.textline(RX + 42, AY + 107, 190, 8)
w.circle(RX + COL_R - 48, AY + 111, 15, fill=FILL_D)
w.tag(RX + 24, AY + 148, "SUGERENCIA")
w.tag(RX + 132, AY + 148, "SUGERENCIA")
w.note(RX, AY + ha + 14, "ENTRADA + 2 ATAJOS")
w.endg()

# ══ 08 · CENTRO CERCANO ══
w.group("08 Centro cercano")
CY = AY + ha + GY_GAP
w.sectionlabel(CY + 10, 8, "UBICACIÓN")
hcc = 200
card(RX, CY, COL_R, hcc, "Centro más cercano", sub=True)
w.circle(RX + 46, CY + 104, 18, fill=None, stroke=BOX_ST, sw=2)
w.rect(RX + 76, CY + 92, 190, 12, 3, fill=FILL_D, stroke=None)
w.textline(RX + 76, CY + 112, 220, 7)
w.btn(RX + 24, CY + 142, COL_R - 48, 40, "Ver en el mapa", solid=False)
w.note(RX, CY + hcc + 14, "ATAJO AL MAPA")
w.endg()

svg = w.render(H, "04 Panel")
save("04-panel.svg", svg)
print("frame: %s x %s" % (W, H))
print("columnas: lateral %s · izq %s · der %s" % (SB, COL_L, COL_R))
