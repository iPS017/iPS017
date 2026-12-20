import datetime
import json
import math
import os
import sys
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

FICHIER = Path(__file__).resolve().parent.parent / "langages.json"
API = "https://api.github.com"
AFFICHES = 9
REGROUPES = {"Shell": "Shell, SQL", "PowerShell": "Shell, SQL", "Batchfile": "Shell, SQL", "SQL": "Shell, SQL", "PLpgSQL": "Shell, SQL", "TSQL": "Shell, SQL"}
COULEURS = {
    "TypeScript": "#3178c6", "Rust": "#dea584", "JavaScript": "#f1e05a", "HTML": "#e34c26", "Java": "#b07219",
    "CSS": "#663399", "SCSS": "#c6538c", "Vue": "#41b883", "Python": "#3572a5", "PHP": "#4f5d95",
    "Shell, SQL": "#89e051", "Kotlin": "#a97bff", "Swift": "#f05138", "Nix": "#7e7eff", "Dockerfile": "#384d54",
    "Go": "#00add8", "C": "#555555", "C++": "#f34b7d", "C#": "#178600", "Svelte": "#ff3e00", "Astro": "#ff5a03",
    "Lua": "#000080", "Dart": "#00b4ab", "Ruby": "#701516", "MDX": "#fcb32c", "GLSL": "#5686a5", "Autres": "#5a5a5a",
}


def demander(chemin, jeton):
    requete = urllib.request.Request(API + chemin, headers={
        "Authorization": f"Bearer {jeton}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "profil-langages",
    })
    with urllib.request.urlopen(requete, timeout=30) as reponse:
        return json.load(reponse)


def depots(jeton):
    moi = demander("/user", jeton)["login"]
    trouves, page = [], 1
    while True:
        lot = demander(f"/user/repos?affiliation=owner&per_page=100&page={page}", jeton)
        trouves += [d["full_name"] for d in lot if not d["fork"] and d["name"].lower() != moi.lower()]
        if len(lot) < 100:
            return trouves
        page += 1


def parts(jeton):
    cumul, comptes, poids_total = {}, 0, 0.0
    for nom in depots(jeton):
        octets = demander(f"/repos/{nom}/languages", jeton)
        total = sum(octets.values())
        if not total:
            continue
        comptes += 1
        poids = math.sqrt(total)
        poids_total += poids
        for langage, taille in octets.items():
            groupe = REGROUPES.get(langage, langage)
            cumul[groupe] = cumul.get(groupe, 0) + poids * taille / total
    if not comptes:
        sys.exit("aucun projet lisible : jeton sans accès aux dépôts")
    classes = sorted(((nom, 100 * somme / poids_total) for nom, somme in cumul.items()), key=lambda paire: -paire[1])
    gardes = classes[:AFFICHES]
    reste = sum(part for _, part in classes[AFFICHES:])
    if reste >= 0.05:
        gardes.append(("Autres", reste))
    arrondis = [[nom, round(part, 1)] for nom, part in gardes]
    arrondis[0][1] = round(arrondis[0][1] + 100 - sum(part for _, part in arrondis), 1)
    return comptes, [{"nom": nom, "part": part, "couleur": COULEURS.get(nom, "#8a8a8a")} for nom, part in arrondis]


def principal():
    jeton = os.environ.get("JETON", "").strip()
    if not jeton:
        print("jeton absent : pourcentages gardés")
        return
    ancien = json.loads(FICHIER.read_text()) if FICHIER.exists() else {}
    projets, langages = parts(jeton)
    if projets * 2 < ancien.get("projets", 0):
        if jeton.startswith("github_pat_"):
            conseil = "jeton à grain fin : choisir All repositories dans Repository access"
        elif jeton.startswith("ghp_"):
            conseil = "jeton classique : cocher la portée repo"
        else:
            conseil = "jeton d'un type inconnu"
        sys.exit(f"{projets} projets lisibles contre {ancien['projets']} la dernière fois : pourcentages gardés ({conseil})")
    if ancien.get("projets") == projets and ancien.get("langages") == langages:
        print(f"{projets} projets, rien de changé")
        return
    jour = datetime.datetime.now(ZoneInfo("Europe/Paris")).date().isoformat()
    FICHIER.write_text(json.dumps({"date": jour, "projets": projets, "langages": langages}, ensure_ascii=False, indent=2) + "\n")
    print(f"{projets} projets, pourcentages mis à jour")


principal()
