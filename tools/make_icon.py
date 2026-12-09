"""Gera assets/icon.ico: ovo digital original (circuitos + brilho) sobre fundo de vidro.

Arte própria: não reproduz nenhum personagem existente.
"""

import math
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

S = 1024
OUT = Path(__file__).resolve().parent.parent / "assets"


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def gradient(size, c1, c2, vertical=True):
    w, h = size
    g = Image.new("RGBA", size)
    px = g.load()
    for y in range(h):
        for x in range(w):
            t = y / h if vertical else (x + y) / (w + h)
            px[x, y] = lerp(c1, c2, t)
    return g


def egg_mask(cx, cy, rx, ry):
    """Ovo: mais estreito em cima, mais largo embaixo."""
    m = Image.new("L", (S, S), 0)
    pts = []
    for k in range(720):
        a = 2 * math.pi * k / 720
        x, y = math.sin(a), -math.cos(a)
        k_top = 0.80 if y < 0 else 1.0          # estreita a parte de cima
        pts.append((cx + rx * x * (k_top + (1 - k_top) * (1 + y)), cy + ry * y))
    ImageDraw.Draw(m).polygon(pts, fill=255)
    return m


def make() -> Image.Image:
    icon = Image.new("RGBA", (S, S), (0, 0, 0, 0))

    # ---- base de vidro escura (mesma paleta da interface)
    pad, radius = int(S * 0.05), int(S * 0.23)
    base_mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(base_mask).rounded_rectangle((pad, pad, S - pad, S - pad), radius, fill=255)
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((pad, pad + 26, S - pad, S - pad + 26), radius, fill=(5, 8, 25, 170))
    icon.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(30)))
    base = gradient((S, S), (28, 40, 110, 255), (60, 22, 110, 255), vertical=False)
    base.putalpha(base_mask)
    icon.alpha_composite(base)

    # halo atrás do ovo
    halo = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((S * .18, S * .14, S * .82, S * .9), fill=(124, 196, 255, 150))
    halo = halo.filter(ImageFilter.GaussianBlur(70))
    halo.putalpha(ImageChops.multiply(halo.getchannel("A"), base_mask))
    icon.alpha_composite(halo)

    # ---- ovo
    cx, cy, rx, ry = S * .5, S * .53, S * .27, S * .34
    em = egg_mask(cx, cy, rx, ry)
    egg = gradient((S, S), (255, 255, 255, 255), (178, 205, 255, 255))
    # manchas suaves em ciano/roxo
    spots = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(spots)
    for (x, y, r, col) in ((.40, .40, .07, (124, 196, 255, 230)), (.62, .52, .09, (178, 140, 255, 220)),
                           (.45, .70, .08, (124, 196, 255, 220)), (.63, .33, .045, (178, 140, 255, 200)),
                           (.33, .58, .045, (178, 140, 255, 200))):
        sd.ellipse((S * (x - r), S * (y - r), S * (x + r), S * (y + r)), fill=col)
    egg.alpha_composite(spots.filter(ImageFilter.GaussianBlur(4)))

    # circuitos
    circ = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    cd = ImageDraw.Draw(circ)
    line = (70, 110, 220, 255)
    w = int(S * .012)
    paths = [
        [(.50, .22), (.50, .36), (.58, .44), (.58, .58)],
        [(.36, .45), (.44, .45), (.50, .51), (.50, .80)],
        [(.66, .64), (.58, .64), (.54, .70), (.54, .86)],
        [(.30, .66), (.40, .66), (.44, .62)],
    ]
    for p in paths:
        pts = [(S * x, S * y) for x, y in p]
        cd.line(pts, fill=line, width=w, joint="curve")
        for (x, y) in (pts[0], pts[-1]):
            r = S * .018
            cd.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 255), outline=line, width=w)
    glow = circ.filter(ImageFilter.GaussianBlur(10))
    egg.alpha_composite(glow)
    egg.alpha_composite(circ)

    # brilho de vidro no ovo
    gl = Image.new("L", (S, S), 0)
    ImageDraw.Draw(gl).ellipse((S * .34, S * .22, S * .50, S * .44), fill=200)
    gl = gl.filter(ImageFilter.GaussianBlur(22))
    white = Image.new("RGBA", (S, S), (255, 255, 255, 0))
    white.putalpha(gl)
    egg.alpha_composite(white)

    # sombra interna embaixo
    inner = Image.new("L", (S, S), 0)
    ImageDraw.Draw(inner).ellipse((S * .2, S * .62, S * .8, S * 1.05), fill=90)
    inner = inner.filter(ImageFilter.GaussianBlur(40))
    dark = Image.new("RGBA", (S, S), (40, 30, 120, 0))
    dark.putalpha(inner)
    egg.alpha_composite(dark)

    egg.putalpha(ImageChops.multiply(egg.getchannel("A"), em))
    # sombra do ovo
    esh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(esh).ellipse((S * .3, S * .82, S * .7, S * .9), fill=(5, 5, 30, 160))
    icon.alpha_composite(esh.filter(ImageFilter.GaussianBlur(18)))
    icon.alpha_composite(egg)
    # contorno do ovo
    edge = em.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(7))
    rim = Image.new("RGBA", (S, S), (255, 255, 255, 0))
    rim.putalpha(edge.point(lambda v: 150 if v else 0))
    icon.alpha_composite(rim)

    # brilho de vidro na base e borda clara
    gloss = Image.new("L", (S, S), 0)
    ImageDraw.Draw(gloss).ellipse((-S * .3, -S * .7, S * 1.3, S * .42), fill=40)
    gloss = ImageChops.multiply(gloss.filter(ImageFilter.GaussianBlur(10)), base_mask)
    g2 = Image.new("RGBA", (S, S), (255, 255, 255, 0))
    g2.putalpha(gloss)
    icon.alpha_composite(g2)
    ring = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(ring).rounded_rectangle((pad, pad, S - pad, S - pad), radius, outline=(255, 255, 255, 90), width=10)
    icon.alpha_composite(ring)

    # brilhos (sparkles)
    sp = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    spd = ImageDraw.Draw(sp)
    for (x, y, r) in ((.78, .24, .045), (.22, .30, .03), (.80, .70, .025)):
        X, Y, R = S * x, S * y, S * r
        spd.polygon([(X, Y - R), (X + R * .25, Y - R * .25), (X + R, Y), (X + R * .25, Y + R * .25),
                     (X, Y + R), (X - R * .25, Y + R * .25), (X - R, Y), (X - R * .25, Y - R * .25)],
                    fill=(255, 255, 255, 235))
    icon.alpha_composite(sp.filter(ImageFilter.GaussianBlur(2)))
    icon.alpha_composite(sp)
    return icon


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    img = make()
    img.resize((256, 256), Image.LANCZOS).save(OUT / "icon.png")
    img.save(OUT / "icon.ico", sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    print("ok", OUT / "icon.ico")
