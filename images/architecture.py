# Génère les schémas images/architecture-{en,fr}.svg : py -3 architecture.py (depuis images/).
# Les PNG affichés par les README sont rendus depuis ces SVG (l'appli GitHub mobile n'affiche pas les SVG).
# Seulement ce qui a tourné sur le vrai télescope.
import random
W, H = 1000, 540
T = dict(bg="#ffffff", card="#f6f8fa", stroke="#d0d7de", text="#1f2328", sub="#59636e",
         hw="#bf6a02", sw="#0a7d6e", okc="#1a7f37", sky1="#0b1d3a", sky2="#1d3b6e", star="#ffffff")
FONT = "Segoe UI, -apple-system, Helvetica, Arial, sans-serif"
def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def card(x, y, w, h, accent, title, lines, badge=None, big=False):
    t = T
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{t["card"]}" stroke="{t["stroke"]}"/>',
         f'<rect x="{x}" y="{y+12}" width="4" height="{h-24}" rx="2" fill="{accent}"/>',
         f'<text x="{x+18}" y="{y+(32 if big else 27)}" font-size="{18 if big else 15}" font-weight="600" fill="{t["text"]}">{esc(title)}</text>']
    if badge:
        bw = 6.3 * len(badge) + 26
        o.append(f'<rect x="{x+w-bw-10}" y="{y+12}" width="{bw}" height="20" rx="10" fill="none" stroke="{t["okc"]}"/>')
        o.append(f'<circle cx="{x+w-bw+2}" cy="{y+22}" r="3.5" fill="{t["okc"]}"/>')
        o.append(f'<text x="{x+w-bw/2-4}" y="{y+26}" font-size="11" text-anchor="middle" fill="{t["okc"]}">{esc(badge)}</text>')
    y0 = y + (60 if big else 48)
    for i, l in enumerate(lines):
        o.append(f'<text x="{x+18}" y="{y0+i*(19 if big else 17)}" font-size="{13.5 if big else 12.5}" fill="{t["sub"]}">{esc(l)}</text>')
    return o

def wire(x1, y1, x2, y2, color):
    mx = (x1 + x2) / 2
    return [f'<path d="M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}" fill="none" stroke="{color}" stroke-width="1.6" opacity="0.85"/>',
            f'<circle cx="{x1}" cy="{y1}" r="3" fill="{color}"/>', f'<circle cx="{x2}" cy="{y2}" r="3" fill="{color}"/>']

def build(lang):
    t, L = T, LANG[lang]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}" role="img" aria-label="{esc(L["aria"])}">',
         f'<defs><linearGradient id="sky" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["sky1"]}"/><stop offset="1" stop-color="{t["sky2"]}"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" rx="14" fill="{t["bg"]}"/>',
         f'<rect x="0" y="0" width="{W}" height="86" rx="14" fill="url(#sky)"/><rect x="0" y="60" width="{W}" height="26" fill="url(#sky)"/>']
    rnd = random.Random(1800)
    for _ in range(90):
        x, y, r = rnd.uniform(8, W-8), rnd.uniform(6, 80), rnd.choice([0.5, 0.6, 0.8, 0.8, 1.1, 1.5])
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{t["star"]}" opacity="{rnd.uniform(0.35, 0.95):.2f}"/>')
    jx, jy = 905, 43
    o += [f'<circle cx="{jx}" cy="{jy}" r="13" fill="#d9b48a"/>',
          f'<rect x="{jx-13}" y="{jy-5}" width="26" height="3" fill="#b07a4f" opacity="0.8"/>',
          f'<rect x="{jx-12}" y="{jy+2}" width="24" height="2.5" fill="#b07a4f" opacity="0.7"/>',
          f'<ellipse cx="{jx+5}" cy="{jy+5}" rx="2.6" ry="1.6" fill="#a4553a"/>']
    for dx in (-44, -27, 24, 52):
        o.append(f'<circle cx="{jx+dx}" cy="{jy+1}" r="1.7" fill="#fff" opacity="0.9"/>')
    o += [f'<text x="34" y="46" font-size="26" font-weight="700" fill="#ffffff" letter-spacing="1">GRAVITON</text>',
          f'<text x="34" y="70" font-size="13.5" fill="#c9d6ea">{esc(L["tagline"])}</text>']
    for x, lab, c in ((30, L["col_hw"], t["hw"]), (600, L["col_pc"], t["sw"])):
        o.append(f'<text x="{x}" y="118" font-size="11.5" font-weight="700" letter-spacing="1.4" fill="{c}">{esc(lab.upper())}</text>')
    hw = [(140, L["foc_t"], L["foc_l"]), (262, L["mnt_t"], L["mnt_l"]), (384, L["cam_t"], L["cam_l"])]
    for y, ti, li in hw:
        o += card(30, y, 300, 104, t["hw"], ti, li, badge=L["ok"])
    ax, ay, aw, ah = 600, 232, 370, 150
    o += card(ax, ay, aw, ah, t["sw"], L["app_t"], L["app_l"], badge=L["ok"], big=True)
    for i, (y, *_r) in enumerate(hw):
        o += wire(330, y + 52, ax, ay + 56 + i * 28, t["hw"])
    cx = (330 + ax) / 2
    o.append(f'<rect x="{cx-22}" y="196" width="44" height="20" rx="10" fill="{t["bg"]}" stroke="{t["stroke"]}"/>')
    o.append(f'<text x="{cx}" y="210" font-size="11" text-anchor="middle" fill="{t["sub"]}">USB</text>')
    o.append(f'<text x="600" y="440" font-size="11.5" font-weight="700" letter-spacing="1.4" fill="{t["sub"]}">{esc(L["repos"].upper())}</text>')
    o.append(f'<text x="600" y="462" font-size="13" fill="{t["text"]}"><tspan fill="{t["hw"]}" font-weight="600">graviton-hardware</tspan>  {esc(L["r_hw"])}</text>')
    o.append(f'<text x="600" y="482" font-size="13" fill="{t["text"]}"><tspan fill="{t["sw"]}" font-weight="600">graviton-software</tspan>  {esc(L["r_sw"])}</text>')
    o.append(f'<circle cx="34" cy="516" r="4" fill="{t["okc"]}"/><text x="44" y="520" font-size="11.5" fill="{t["sub"]}">{esc(L["leg_ok"])}</text>')
    o.append('</svg>')
    return "\n".join(o)

LANG = {
 "en": dict(aria="Graviton architecture: motorized focuser, EQ5 mount and camera connected over USB to the Graviton desktop application",
   tagline="An imaging station for a manual telescope, free for non-commercial use",
   col_hw="On the telescope", col_pc="On the computer",
   foc_t="Motorized focuser", foc_l=["ESP32-C6, Moonlite protocol", "Printed flexible coupling on the", "original focus knob"],
   mnt_t="EQ5 mount, both axes", mnt_l=["ESP32-C6, LX200 firmware", "TMC2209, direct drive on the worm", "shafts, no belt, no extra gearbox"],
   cam_t="Camera", cam_l=["ZWO ASI585MC", "Live preview and captures"],
   app_t="Graviton application", app_l=["Mount hand control and focuser", "Camera preview and captures", "Autofocus", "Windows desktop, Python"],
   ok="on hardware", repos="Repositories",
   r_hw="CAD, STL, firmware", r_sw="desktop application",
   leg_ok="used on the real telescope (bench and daylight tests)"),
 "fr": dict(aria="Architecture de Graviton : focuser motorisé, monture EQ5 et caméra reliés en USB à l'application de bureau Graviton",
   tagline="Une station d'imagerie pour télescope manuel, gratuite hors usage commercial",
   col_hw="Sur le télescope", col_pc="Sur l'ordinateur",
   foc_t="Focuser motorisé", foc_l=["ESP32-C6, protocole Moonlite", "Accouplement souple imprimé sur", "la molette d'origine"],
   mnt_t="Monture EQ5 (2 axes)", mnt_l=["ESP32-C6, firmware LX200", "TMC2209 en prise directe sur les vis", "sans fin, sans courroie ni réducteur"],
   cam_t="Caméra", cam_l=["ZWO ASI585MC", "Aperçu en direct et captures"],
   app_t="Application Graviton", app_l=["Raquette de la monture et focuser", "Aperçu et captures de la caméra", "Autofocus", "Bureau Windows, Python"],
   ok="matériel", repos="Dépôts",
   r_hw="CAO, STL, firmware", r_sw="application de bureau",
   leg_ok="utilisé sur le vrai télescope (essais au banc et de jour)"),
}
for lang in ("en", "fr"):
    open(f"architecture-{lang}.svg", "w", encoding="utf-8").write(build(lang))
print("ok")
