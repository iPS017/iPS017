import datetime
import os
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

README = Path(__file__).resolve().parent.parent / "README.md"


def age(naissance, jour):
    return jour.year - naissance.year - ((jour.month, jour.day) < (naissance.month, naissance.day))


def principal():
    naissance = datetime.date.fromisoformat(os.environ["NAISSANCE"].strip())
    jour = datetime.date.fromisoformat(os.environ["JOUR"]) if os.environ.get("JOUR") else datetime.datetime.now(ZoneInfo("Europe/Paris")).date()
    texte = README.read_text()
    nouveau, trouves = re.subn(r"J'ai \d+ ans", f"J'ai {age(naissance, jour)} ans", texte)
    if trouves != 1:
        sys.exit("phrase de l'âge introuvable dans le README")
    if nouveau != texte:
        README.write_text(nouveau)
        print("âge mis à jour")


principal()
