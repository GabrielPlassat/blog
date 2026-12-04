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
    archives = []
    for src in sources:
        if INDEX_OK:
            trouve = INDEX.get(cle(src))
            if trouve:
                archives.append(f"https://web.archive.org/web/{trouve[0]}id_/{trouve[1]}")
        else:
            archives.append(ARCHIVE + src)
    # d'abord en direct, puis dans les archives
    return sources + archives


HOTES_MORTS = set()
INDEX = {}  # adresse sans http:// -> (horodatage, adresse d'origine)
INDEX_OK = False


def cle(url):
    url = re.sub(r"^https?://", "", url).lower()
    return url[4:] if url.startswith("www.") else url


def charger_index():
    """Demande à web.archive.org la liste de tout ce qu'il a archivé sous les anciens dossiers."""
    global INDEX_OK
    for prefixe in ("transportsdufutur.typepad.fr/.a/",
                    "transportsdufutur.ademe.fr/wp-content/uploads/sites/6/"):
        try:
            r = SESSION.get("https://web.archive.org/cdx/search/cdx", timeout=180, params={
                "url": prefixe, "matchType": "prefix", "output": "json",
                "fl": "original,timestamp", "filter": "statuscode:200", "collapse": "urlkey"})
            lignes = r.json()[1:]
        except Exception as e:
            print(f"Index indisponible pour {prefixe} : {e}")
            continue
        for original, horodatage in lignes:
            INDEX.setdefault(cle(original), (horodatage, original))
        INDEX_OK = True
        print(f"Index {prefixe} : {len(lignes)} adresses archivées")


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
    debut = r.content[:512].lstrip().lower()
    deguise = debut.startswith((b"<!doctype", b"<html", b"<head", b"<script")) or b"<html" in debut
    if r.status_code == 200 and len(r.content) > 200 and "html" not in type_ and not deguise:
        return r.content
    return None


def main():
    debut, budget = time.time(), float(os.environ.get("DUREE_MAX_MINUTES", "60")) * 60
    charger_index()
    manquants = fichiers_manquants()
    print(f"{len(manquants)} fichiers manquants")
    rapport = "scripts/rapport-images.csv"
    anciens = {}
    if os.path.exists(rapport):
        for ligne in list(csv.reader(open(rapport, encoding="utf-8"), delimiter=";"))[1:]:
            anciens[ligne[0]] = ligne
    lignes, trouves = [], 0
    for i, (chemin, article) in enumerate(sorted(manquants.items()), 1):
        if time.time() - debut > budget:
            print("Temps écoulé : on enregistre ce qui a été trouvé, relancer pour la suite.")
            break
        contenu, source = None, ""
        for url in adresses_possibles(chemin):
            contenu = telecharger(url)
            time.sleep(0.5 if "archive.org" in url else 0.1)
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
    for ligne in lignes:
        anciens[ligne[0]] = ligne
    with open(rapport, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["fichier", "article", "résultat", "source"])
        w.writerows(sorted(anciens.values()))
    print(f"{trouves} récupérés sur {len(manquants)}")


if __name__ == "__main__":
    sys.exit(main())
