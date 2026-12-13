# Reproduit en GIF l'animation de démarrage de l'écran OLED du focuser (firmware/focuser/ecran.cpp,
# ecranDemarrage), avec les mêmes formules. Police : 5×7 dessinée ici à l'image de la police par défaut
# d'Adafruit GFX (seules les lettres utilisées). Lancer depuis images/ : py -3 oled_demarrage.py
import math
from PIL import Image, ImageDraw

W, H = 128, 64
ZOOM = 5
FPS = 25

base = [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1),
        (.5,.5,0),(.5,.5,1),(.5,0,.5),(.5,1,.5),(0,.5,.5),(1,.5,.5),
        (.25,.25,.25),(.25,.75,.75),(.75,.25,.75),(.75,.75,.25)]
atomes = [[c - 0.5 for c in p] for p in base]
liaisons = []
for i in range(14, 18):
    for j in range(14):
        d = math.sqrt(sum((atomes[i][k] - atomes[j][k]) ** 2 for k in range(3)))
        if abs(d - 0.4330) < 0.01 and len(liaisons) < 16:
            liaisons.append((i, j))

GLYPHES = {  # 5 colonnes × 7 lignes
 "G": ["01110","10001","10000","10111","10001","10001","01111"],
 "R": ["11110","10001","10001","11110","10100","10010","10001"],
 "A": ["01110","10001","10001","11111","10001","10001","10001"],
 "V": ["10001","10001","10001","10001","10001","01010","00100"],
 "I": ["01110","00100","00100","00100","00100","00100","01110"],
 "T": ["11111","00100","00100","00100","00100","00100","00100"],
 "O": ["01110","10001","10001","10001","10001","10001","01110"],
 "N": ["10001","10001","11001","10101","10011","10001","10001"],
 "H": ["10001","10001","10001","11111","10001","10001","10001"],
 "L": ["10000","10000","10000","10000","10000","10000","11111"],
}

class Oled:
    def __init__(self):
        self.p = [[0] * W for _ in range(H)]
    def pix(self, x, y, v=1):
        x, y = int(x), int(y)
        if 0 <= x < W and 0 <= y < H:
            self.p[y][x] = v
    def ligne(self, x0, y0, x1, y1):
        x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        e = dx + dy
        while True:
            self.pix(x0, y0)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * e
            if e2 >= dy:
                e += dy; x0 += sx
            if e2 <= dx:
                e += dx; y0 += sy
    def hligne(self, x, y, w, v=1):
        for i in range(int(w)):
            self.pix(x + i, y, v)
    def rect_plein(self, x, y, w, h, v=1):
        for j in range(h):
            self.hligne(x, y + j, w, v)
    def cercle(self, cx, cy, r, plein=False):
        for y in range(-r, r + 1):
            for x in range(-r, r + 1):
                d = math.hypot(x, y)
                if (d <= r + 0.3) if plein else (r - 0.5 <= d <= r + 0.5):
                    self.pix(cx + x, cy + y)
    def texte(self, x, y, s, taille):
        for n, ch in enumerate(s):
            g = GLYPHES[ch]
            for r, ligne in enumerate(g):
                for c, b in enumerate(ligne):
                    if b == "1":
                        self.rect_plein(x + (n * 6 + c) * taille, y + r * taille, taille, taille)

def projeter(p, lacet, tangage, distance, cx, cy):
    cl, sl, ct, st = math.cos(lacet), math.sin(lacet), math.cos(tangage), math.sin(tangage)
    x = p[0] * cl + p[2] * sl
    z = -p[0] * sl + p[2] * cl
    y = p[1] * ct - z * st
    zr = p[1] * st + z * ct
    d = distance - zr
    vis = d > 0.3
    e = 58.0 / d if vis else 0
    return int(cx + x * e), int(cy - y * e), e, vis

def maille(o, lacet, distance, cy, densite):
    tg = 0.42
    pr = [projeter(a, lacet, tg, distance, 64, cy) for a in atomes]
    for b, (i, j) in enumerate(liaisons):
        if (b * 37 % 100) / 100 > densite:
            continue
        a, c = pr[i], pr[j]
        if a[3] and c[3]:
            o.ligne(a[0], a[1], c[0], c[1])
    for i, q in enumerate(pr):
        if not q[3] or (i * 53 % 100) / 100 > densite:
            continue
        r = max(1, min(4, int(q[2] * 0.07)))
        o.cercle(q[0], q[1], r, plein=(i >= 14))
    for k in range(3):
        ang = k * math.pi / 3 + 0.3
        for s in range(40):
            if (((s + k * 7) * 29) % 100) / 100 > densite:
                continue
            a = s * 2 * math.pi / 40
            p = (math.cos(a) * .95, math.sin(a) * .95 * math.cos(ang), math.sin(a) * .95 * math.sin(ang))
            q = projeter(p, lacet * 0.6, tg, distance, 64, cy)
            if q[3]:
                o.pix(q[0], q[1])

def grille(o, t):
    hz = 46
    o.hligne(0, hz, 128)
    for i in range(-6, 7):
        o.ligne(64 + i * 6, hz, 64 + i * 34, 64)
    defile = (t * 1.6) % 1.0
    for k in range(5):
        u = (k + defile) / 5
        y = hz + int(u * u * (64 - hz))
        if hz < y < 64:
            o.hligne(0, y, 128)

def soleil(o, cx, cy, r):
    for y in range(-r, 1):
        if y < -r // 3 and ((-y) % 4) == 3:
            continue
        w = int(math.sqrt(r * r - y * y))
        o.hligne(cx - w, cy + y, 2 * w)

def lisser(a):
    a = max(0.0, min(1.0, a))
    return a * a * (3 - 2 * a)

def image(t):
    o = Oled()
    arrivee, depart = lisser(t / 2.6), lisser((t - 2.6) / 0.9)
    distance = 9.0 - 6.2 * arrivee - 2.2 * depart
    maille(o, -0.7 + t * 1.25, distance, 24, 1.0 - depart)
    if t > 2.9:
        a = lisser((t - 2.9) / 0.8)
        soleil(o, 64, 46, int(4 + 12 * a))
        lettres = max(0, min(8, int((t - 3.0) / 0.08)))
        o.rect_plein(16, 12, 96, 20, 0)
        o.texte(16, 14, "GRAVITON"[:lettres], 2)
        if lettres < 8 and int(t * 1000 / 90) % 2:
            o.rect_plein(16 + lettres * 12, 14, 10, 14)
    grille(o, t)
    if t > 3.8:
        o.texte(114, 56, "HL", 1)
    return o

ALLUME, FOND, BORD = (214, 236, 255), (6, 8, 14), (26, 30, 40)
def vers_png(o, lum=1.0):
    m = 18
    im = Image.new("RGB", (W * ZOOM + 2 * m, H * ZOOM + 2 * m), BORD)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([m - 6, m - 6, m + W * ZOOM + 5, m + H * ZOOM + 5], radius=8, fill=FOND)
    c = tuple(int(FOND[k] + (ALLUME[k] - FOND[k]) * lum) for k in range(3))
    for y in range(H):
        for x in range(W):
            if o.p[y][x]:
                d.rectangle([m + x * ZOOM, m + y * ZOOM, m + x * ZOOM + ZOOM - 2, m + y * ZOOM + ZOOM - 2], fill=c)
    return im

images = [vers_png(image(i / FPS)) for i in range(int(5.2 * FPS))]
fin = image(5.2 - 1e-3)
images += [vers_png(fin, lum=max(0.0, 1 - k / 8)) for k in range(9)]
images += [vers_png(Oled())] * 12
pal = [im.convert("P", palette=Image.ADAPTIVE, colors=16) for im in images]
pal[0].save("focuser_oled_demarrage.gif", save_all=True, append_images=pal[1:], duration=int(1000 / FPS), loop=0, optimize=True)
print(len(images), "images")
