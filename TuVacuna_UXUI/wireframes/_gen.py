# -*- coding: utf-8 -*-
"""
Generador de wireframes SVG para importar en Figma.

Por qué un script y no SVG a mano: las coordenadas se calculan solas, así que
no hay cajas desalineadas por una resta mal hecha. Además deja armar las 8
pantallas con el mismo sistema.

En Figma: File > Place image / o arrastrar el .svg al canvas.
Los <g id="..."> llegan como nombres de capa y los <text> como texto editable.
"""
import io, os

# ── sistema de wireframe (escala de grises: un wireframe no lleva color) ──
BG      = "#FFFFFF"
BOX     = "#EDEFF2"   # relleno de caja / placeholder
BOX_ST  = "#C9CED6"   # borde de caja
FILL_D  = "#3F4753"   # bloque sólido (botón primario, barra activa)
FILL_M  = "#B9BFC8"   # bloque medio (imagen, avatar)
LINE    = "#DCE0E6"   # divisor
TXT     = "#3F4753"   # texto principal
TXT_2   = "#8A929D"   # texto secundario
NOTE    = "#A8AFB9"   # anotación / cota
FONT    = "Inter, sans-serif"

W = 1440          # ancho de frame desktop
M = 100           # margen lateral
CW = W - M * 2    # ancho de contenido = 1240


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


class WF:
    def __init__(self, w=W):
        self.w = w
        self.parts = []
        self.y = 0          # cursor vertical

    # ── primitivas ──
    def rect(self, x, y, w, h, r=0, fill=BOX, stroke=BOX_ST, sw=1, op=None):
        o = ' opacity="%s"' % op if op else ""
        st = ' stroke="%s" stroke-width="%s"' % (stroke, sw) if stroke else ""
        self.parts.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"%s%s/>'
                          % (x, y, w, h, r, fill, st, o))

    def line(self, x1, y1, x2, y2, c=LINE, sw=1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ""
        self.parts.append('<path d="M%s %sH%s" stroke="%s" stroke-width="%s"%s/>'
                          % (x1, y1, x2, c, sw, d) if y1 == y2 else
                          '<path d="M%s %sL%s %s" stroke="%s" stroke-width="%s"%s/>'
                          % (x1, y1, x2, y2, c, sw, d))

    def text(self, x, y, s, size=14, fill=TXT, weight=400, anchor="start", ls=0):
        self.parts.append(
            '<text x="%s" y="%s" font-family="%s" font-size="%s" font-weight="%s" '
            'fill="%s" text-anchor="%s" letter-spacing="%s">%s</text>'
            % (x, y, FONT, size, weight, fill, anchor, ls, esc(s)))

    def circle(self, cx, cy, r, fill=FILL_M, stroke=None, sw=1):
        st = ' stroke="%s" stroke-width="%s"' % (stroke, sw) if stroke else ""
        self.parts.append('<circle cx="%s" cy="%s" r="%s" fill="%s"%s/>' % (cx, cy, r, fill, st))

    # ── compuestos ──
    def group(self, name):
        """Abre un grupo: llega a Figma como nombre de capa."""
        self.parts.append('<g id="%s">' % esc(name))
        return self

    def endg(self):
        self.parts.append('</g>')

    def placeholder(self, x, y, w, h, label, r=8):
        """Caja gris con aspa y rótulo: el 'acá va una imagen' del wireframe."""
        self.rect(x, y, w, h, r)
        self.parts.append('<path d="M%s %sL%s %sM%s %sL%s %s" stroke="%s" stroke-width="1"/>'
                          % (x, y, x + w, y + h, x + w, y, x, y + h, BOX_ST))
        self.rect(x + w / 2 - 60, y + h / 2 - 13, 120, 26, 13, fill=BG, stroke=BOX_ST)
        self.text(x + w / 2, y + h / 2 + 4, label, 11, TXT_2, 500, "middle", .4)

    def textline(self, x, y, w, h=9):
        """Renglón de texto simulado."""
        self.rect(x, y, w, h, h / 2, fill=BOX, stroke=None)

    def textblock(self, x, y, w, n=3, gap=15, last=.62):
        for i in range(n):
            ww = w if i < n - 1 else w * last
            self.textline(x, y + i * gap, ww)
        return y + (n - 1) * gap + 9

    def btn(self, x, y, w, h, label, solid=True):
        self.rect(x, y, w, h, h / 2, fill=(FILL_D if solid else BG),
                  stroke=(None if solid else BOX_ST))
        self.text(x + w / 2, y + h / 2 + 4.5, label, 13,
                  ("#FFFFFF" if solid else TXT), 600, "middle", .2)

    def tag(self, x, y, label, w=None, h=24):
        tw = w or (len(label) * 6.6 + 22)
        self.rect(x, y, tw, h, h / 2, fill=BG, stroke=BOX_ST)
        self.text(x + tw / 2, y + h / 2 + 4, label, 10.5, TXT_2, 500, "middle", .6)
        return tw

    def note(self, x, y, label):
        """Anotación de wireframe (no es parte de la UI)."""
        self.text(x, y, label, 10.5, NOTE, 500, "start", 1.1)

    def sectionlabel(self, y, n, label):
        """Marcador de sección al margen izquierdo."""
        self.text(40, y, "%02d" % n, 11, NOTE, 700, "start", 1)
        self.text(40, y + 15, label, 9.5, NOTE, 500, "start", .9)

    # ── salida ──
    def render(self, h, title):
        head = ('<svg xmlns="http://www.w3.org/2000/svg" width="%s" height="%s" '
                'viewBox="0 0 %s %s" fill="none">\n' % (self.w, h, self.w, h))
        head += '<rect width="%s" height="%s" fill="%s"/>\n' % (self.w, h, BG)
        return head + "\n".join(self.parts) + "\n</svg>\n"


def save(name, svg):
    d = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(d, name)
    io.open(p, "w", encoding="utf-8").write(svg)
    print("%s  (%d KB)" % (name, len(svg) // 1024))
    return p
