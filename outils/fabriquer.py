import json
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ICI = Path(__file__).resolve().parent.parent
SORTIE = ICI / "assets"
FOND = "#0a0a0a"
BORD = "#1f1f1f"
TEXTE = "#ededed"
GRIS = "#8a8a8a"
ACCENT = "#c6ff3d"
SANS = "Inter, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

PHRASES = [
    "Vibe codeur & créatif",
    "Front-end & UI/UX",
    "Rust, TypeScript et Tauri",
    "Tous mes projets auto-hébergés",
]

LOGOS = [
    "typescript", "rust", "nextdotjs", "react", "vuedotjs", "tauri", "tailwindcss", "gsap",
    "nodedotjs", "postgresql", "docker", "proxmox", "nixos", "wireguard", "pihole", "cloudflare",
    "python", "openjdk", "discorddotjs", "fedora", "figma", "claude",
]

DOUCE = "0.22 1 0.36 1"


def nombre(valeur):
    return f"{valeur:.2f}".rstrip("0").rstrip(".")


def luminance(couleur):
    canaux = [int(couleur[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lineaires = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in canaux]
    return 0.2126 * lineaires[0] + 0.7152 * lineaires[1] + 0.0722 * lineaires[2]


def lisible(couleur):
    if luminance(couleur) >= 0.08:
        return couleur
    canaux = [int(couleur[i:i + 2], 16) for i in (1, 3, 5)]
    if max(canaux) - min(canaux) < 24:
        return TEXTE
    return "#" + "".join(f"{round(c + (255 - c) * 0.45):02x}" for c in canaux)


def temps_de_frappe(longueur, debut, creneau, frappe, effacement, chasse):
    moments = [(debut + i * frappe / longueur, i * chasse) for i in range(1, longueur + 1)]
    fin = debut + creneau - 0.25
    moments += [(fin - effacement + i * effacement / longueur, (longueur - i) * chasse) for i in range(1, longueur + 1)]
    return moments


def animation_discrete(attribut, moments, cycle, depart):
    points = [(0.0, depart)] + [(t / cycle, v) for t, v in moments]
    temps = ";".join(f"{t:.4f}" for t, _ in points)
    valeurs = ";".join(nombre(v) for _, v in points)
    return f'<animate attributeName="{attribut}" dur="{nombre(cycle)}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{temps}" values="{valeurs}"/>'


def entete():
    largeur, hauteur = 900, 300
    taille, chasse = 24, 14.4
    x0, ligne = 100, 238
    creneau, frappe, effacement = 4.2, 1.4, 0.5
    cycle = creneau * len(PHRASES)
    decoupes, textes, curseur = [], [], []
    for numero, phrase in enumerate(PHRASES):
        moments = temps_de_frappe(len(phrase), numero * creneau, creneau, frappe, effacement, chasse)
        curseur += [(t, x0 + v) for t, v in moments]
        decoupes.append(
            f'<clipPath id="frappe{numero}"><rect x="{x0}" y="{ligne - taille}" height="{taille * 1.5}" width="0">'
            + animation_discrete("width", moments, cycle, 0)
            + "</rect></clipPath>"
        )
        textes.append(
            f'<text x="{x0}" y="{ligne}" font-family="{MONO}" font-size="{taille}" fill="{TEXTE}" '
            f'textLength="{nombre(len(phrase) * chasse)}" lengthAdjust="spacingAndGlyphs" clip-path="url(#frappe{numero})">{escape(phrase)}</text>'
        )
    curseur.sort()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{largeur}" height="{hauteur}" viewBox="0 0 {largeur} {hauteur}" role="img" aria-label="iPS : {escape(", ".join(PHRASES))}">
<title>iPS</title>
<style>
.monte {{ animation: monte 0.9s cubic-bezier(0.22, 1, 0.36, 1) both; }}
.apres {{ animation-delay: 0.25s; }}
.curseur {{ animation: clignote 1.05s steps(1) infinite; }}
@keyframes monte {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
@keyframes clignote {{ 50% {{ opacity: 0; }} }}
@media (prefers-reduced-motion: reduce) {{ .monte, .curseur {{ animation: none; }} }}
</style>
<defs>
<pattern id="points" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.3" fill="#2a2a2a"/></pattern>
<linearGradient id="fondu" x1="0" x2="1" y1="0" y2="0"><stop offset="0.35" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient>
<mask id="masque"><rect width="{largeur}" height="{hauteur}" fill="url(#fondu)"/></mask>
<clipPath id="carte"><rect width="{largeur}" height="{hauteur}" rx="20"/></clipPath>
{"".join(decoupes)}
</defs>
<g clip-path="url(#carte)">
<rect width="{largeur}" height="{hauteur}" fill="{FOND}"/>
<rect width="{largeur}" height="{hauteur}" fill="url(#points)" mask="url(#masque)"/>
</g>
<rect x="0.5" y="0.5" width="{largeur - 1}" height="{hauteur - 1}" rx="19.5" fill="none" stroke="{BORD}"/>
<text x="{largeur - 44}" y="56" text-anchor="end" font-family="{MONO}" font-size="15" fill="{GRIS}">ips.bzh</text>
<g class="monte">
<text x="60" y="172" font-family="{SANS}" font-size="132" font-weight="800" letter-spacing="-4" fill="{TEXTE}" textLength="232" lengthAdjust="spacingAndGlyphs">iPS</text>
<rect x="306" y="146" width="24" height="24" rx="3" fill="{ACCENT}"/>
</g>
<g class="monte apres">
<text x="64" y="{ligne}" font-family="{MONO}" font-size="{taille}" font-weight="700" fill="{ACCENT}">&gt;</text>
{"".join(textes)}
<rect class="curseur" x="{x0}" y="{ligne - 20}" width="12" height="26" fill="{ACCENT}">{animation_discrete("x", curseur, cycle, x0)}</rect>
</g>
</svg>
'''


def langages():
    donnees = json.loads((ICI / "langages.json").read_text())
    liste = [(langage["nom"], langage["part"], langage["couleur"]) for langage in donnees["langages"]]
    jour = "/".join(reversed(donnees["date"].split("-")))
    largeur, marge = 900, 40
    plein = largeur - 2 * marge
    haut, pas, piste_x = 104, 32, 210
    piste = largeur - marge - 70 - piste_x
    hauteur = haut + pas * len(liste) + 44
    plus_grand = max(part for _, part, _ in liste)
    total = sum(part for _, part, _ in liste)
    segments, lignes, x = [], [], marge
    for rang, (nom, part, couleur) in enumerate(liste):
        couleur = lisible(couleur)
        large = plein * part / total
        segments.append(
            f'<rect x="{nombre(x)}" y="44" height="14" width="0" fill="{couleur}">'
            f'<animate attributeName="width" from="0" to="{nombre(large)}" begin="{nombre(0.1 + rang * 0.09)}s" dur="0.45s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{DOUCE}"/></rect>'
        )
        x += large
        y = haut + rang * pas
        barre = piste * part / plus_grand
        debut = 0.5 + rang * 0.08
        lignes.append(
            f'<circle cx="{marge + 6}" cy="{y - 5}" r="5" fill="{couleur}"/>'
            f'<text x="{marge + 22}" y="{y}" font-family="{SANS}" font-size="15" fill="{TEXTE}">{escape(nom)}</text>'
            f'<rect x="{piste_x}" y="{y - 9}" width="{piste}" height="8" rx="4" fill="#191919"/>'
            f'<rect x="{piste_x}" y="{y - 9}" width="0" height="8" rx="4" fill="{couleur}">'
            f'<animate attributeName="width" from="0" to="{nombre(barre)}" begin="{nombre(debut)}s" dur="1.1s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{DOUCE}"/></rect>'
            f'<text x="{largeur - marge}" y="{y}" text-anchor="end" font-family="{MONO}" font-size="14" fill="{GRIS}" opacity="0">{nombre(part).replace(".", ",")} %'
            f'<animate attributeName="opacity" from="0" to="1" begin="{nombre(debut + 0.6)}s" dur="0.4s" fill="freeze"/></text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{largeur}" height="{hauteur}" viewBox="0 0 {largeur} {hauteur}" role="img" aria-label="Langages : {escape(", ".join(f"{n} {nombre(p)} %" for n, p, _ in liste))}">
<title>Langages</title>
<defs><clipPath id="bande"><rect x="{marge}" y="44" width="{plein}" height="14" rx="7"/></clipPath></defs>
<rect x="0.5" y="0.5" width="{largeur - 1}" height="{hauteur - 1}" rx="19.5" fill="{FOND}" stroke="{BORD}"/>
<rect x="{marge}" y="44" width="{plein}" height="14" rx="7" fill="#191919"/>
<g clip-path="url(#bande)">{"".join(segments)}</g>
{"".join(lignes)}
<text x="{largeur - marge}" y="{hauteur - 22}" text-anchor="end" font-family="{MONO}" font-size="12" fill="#5f5f5f">{donnees["projets"]} projets | mis à jour le {jour}</text>
</svg>
'''


def logos(dossier):
    donnees = {icone["slug"]: icone["hex"] for icone in json.loads((dossier / "data" / "simple-icons.json").read_text())}
    tuile, ecart, haut = 64, 16, 20
    pas = tuile + ecart
    longueur = pas * len(LOGOS)
    largeur, hauteur = 900, tuile + 2 * haut
    tuiles = []
    for rang, slug in enumerate(LOGOS):
        source = (dossier / "icons" / f"{slug}.svg").read_text()
        titre = re.search(r"<title>(.*?)</title>", source).group(1)
        trace = re.search(r'<path d="([^"]+)"', source).group(1)
        x = rang * pas
        tuiles.append(
            f'<g transform="translate({x} {haut})"><title>{titre}</title>'
            f'<rect width="{tuile}" height="{tuile}" rx="16" fill="#141414" stroke="#242424"/>'
            f'<path transform="translate(16 16) scale(1.3333)" fill="{lisible("#" + donnees[slug])}" d="{trace}"/></g>'
        )
    rangee = "".join(tuiles)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{largeur}" height="{hauteur}" viewBox="0 0 {largeur} {hauteur}" role="img" aria-label="Technologies : {escape(", ".join(LOGOS))}">
<title>Ma stack</title>
<style>
.defile {{ animation: defile {len(LOGOS) * 2}s linear infinite; }}
@keyframes defile {{ to {{ transform: translateX(-{longueur}px); }} }}
@media (prefers-reduced-motion: reduce) {{ .defile {{ animation: none; }} }}
</style>
<defs>
<linearGradient id="bords" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#000"/><stop offset="0.08" stop-color="#fff"/><stop offset="0.92" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
<mask id="fondu"><rect width="{largeur}" height="{hauteur}" fill="url(#bords)"/></mask>
</defs>
<g mask="url(#fondu)"><g class="defile">{rangee}<g transform="translate({longueur} 0)">{rangee}</g></g></g>
</svg>
'''


def principal():
    SORTIE.mkdir(exist_ok=True)
    if sys.argv[1:] == ["langages"]:
        (SORTIE / "langages.svg").write_text(langages())
    elif len(sys.argv) == 3 and sys.argv[1] == "tout":
        (SORTIE / "entete.svg").write_text(entete())
        (SORTIE / "langages.svg").write_text(langages())
        (SORTIE / "stack.svg").write_text(logos(Path(sys.argv[2])))
    else:
        sys.exit("usage : python3 outils/fabriquer.py langages | tout <dossier du paquet simple-icons>")


principal()
