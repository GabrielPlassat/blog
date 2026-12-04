"""Récupère les images citées dans les articles mais absentes du dépôt.

Pour chaque fichier manquant sous /assets/, le script essaie plusieurs
adresses d'origine (ancien WordPress de Transports du Futur, ancien
Typepad), en direct puis dans les archives de web.archive.org.
Les fichiers trouvés sont enregistrés à leur place dans assets/.
Un rapport est écrit dans scripts/rapport-images.csv.

Lancé par le workflow « Récupérer les images manquantes » (onglet Actions).
"""
import csv
import glob
import os
import re
import sys
import time
import urllib.parse

import requests

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RACINE)

MOTIF = re.compile(
    r"""(?:\{\{\s*site\.baseurl\s*\}\}|\(|src=["']|href=["'])\s*(/?assets/[^)"'\s}|]+)"""
)
WP = "http://transportsdufutur.ademe.fr/wp-content/uploads/sites/6/"
TYPEPAD = "http://transportsdufutur.typepad.fr/.a/"
ARCHIVE = "https://web.archive.org/web/2016id_/"
SESSION = requests.Session()
SESSION.headers["User-Agent"] = "recuperation-images-blog (GabrielPlassat/blog)"


def fichiers_manquants():
    refs = {}
    for f in sorted(glob.glob("_posts/*.md")):
        texte = open(f, encoding="utf-8").read()
        for m in MOTIF.findall(texte):
            chemin = "/" + m.lstrip("/")
            chemin = urllib.parse.unquote(chemin.split("#")[0].split("?")[0])
            refs.setdefault(chemin, f)
    return {c: f for c, f in refs.items() if not os.path.exists("." + c)}


def adresses_possibles(chemin):
    reste = chemin[len("/assets/"):]
    if reste.startswith("images/"):
        reste = reste[len("images/"):]
    sources = [WP + reste]
    nom = os.path.basename(chemin)
    if reste.startswith("old/") and nom.startswith("6a"):
        sources.append(TYPEPAD + os.path.splitext(nom)[0])
    # d'abord en direct, puis dans les archives
    return sources + [ARCHIVE + s for s in sources]


HOTES_MORTS = set()


def telecharger(url):
    hote = urllib.parse.urlparse(url).netloc
    if hote in HOTES_MORTS:
        return None
    try:
        r = SESSION.get(url, timeout=20, allow_redirects=True)
    except (requests.ConnectionError, requests.Timeout):
        # site injoignable : on ne le réessaie pas pour les fichiers suivants
        if "archive.org" not in hote:
            HOTES_MORTS.add(hote)
        return None
    except requests.RequestException:
        return None
    type_ = r.headers.get("Content-Type", "")
    if r.status_code == 200 and len(r.content) > 200 and "html" not in type_:
        return r.content
    return None


def main():
    manquants = fichiers_manquants()
    print(f"{len(manquants)} fichiers manquants")
    lignes, trouves = [], 0
    for i, (chemin, article) in enumerate(sorted(manquants.items()), 1):
        contenu, source = None, ""
        for url in adresses_possibles(chemin):
            contenu = telecharger(url)
            time.sleep(1 if "archive.org" in url else 0.2)
            if contenu:
                source = url
                break
        if contenu:
            os.makedirs(os.path.dirname("." + chemin), exist_ok=True)
            with open("." + chemin, "wb") as sortie:
                sortie.write(contenu)
            trouves += 1
        lignes.append([chemin, article, "trouvé" if contenu else "introuvable", source])
        print(f"[{i}/{len(manquants)}] {'OK ' if contenu else '-- '} {chemin}", flush=True)
    with open("scripts/rapport-images.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["fichier", "article", "résultat", "source"])
        w.writerows(lignes)
    print(f"{trouves} récupérés sur {len(manquants)}")


if __name__ == "__main__":
    sys.exit(main())
