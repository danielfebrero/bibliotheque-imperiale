"""Reconstruire les deux index de consultation et vérifier le fonds hors ligne."""

import argparse
import csv
import hashlib
import io
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from html.parser import HTMLParser
from itertools import groupby
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
COTES = "catalogue/cotes.md"
PISTES = "catalogue/pistes.csv"
SOMMES = "SHA256SUMS"


def lire_csv(nom):
    with open(nom, encoding="utf-8-sig", newline="") as fichier:
        return list(csv.DictReader(fichier))


def cellule(texte):
    return " ".join(texte.splitlines()).replace("|", r"\|")


def index_cotes(documents, fichiers):
    lignes = [
        "# Index des cotes",
        "",
        f"Les {len(documents)} unités de l’inventaire principal sont classées par cote locale. "
        "Le titre mène à la notice du fonds ou au dossier de ses pièces. "
        "La dernière colonne renvoie à la référence citée dans l’inventaire.",
        "",
        "[Accueil et compléments sur une autre branche](../README.md) · "
        "[Inventaire détaillé](../inventaire-documents.csv) · [Pistes de recherche](pistes.csv)",
    ]
    for lettre, groupe in groupby(sorted(documents, key=lambda r: r["id"]), key=lambda r: r["id"][0]):
        lignes.extend(["", f"## {lettre}", "", "| Cote | Document | Date | Référence |", "| --- | --- | --- | --- |"])
        for r in groupe:
            dossier = r["dossier"].rstrip("/")
            notice = dossier + "/README.md"
            chemin = quote(notice if notice in fichiers else dossier + "/", safe="/")
            source = quote(r["notice"], safe=":/?%&=+#,@;~!$'*")
            titre = cellule(r["titre"]).replace("[", r"\[").replace("]", r"\]")
            lignes.append(f"| {r['id']} | [{titre}](../{chemin}) | {cellule(r['date_document'])} | [Notice]({source}) |")
    return ("\n".join(lignes) + "\n").encode()


def index_pistes(registres):
    pistes = {}
    for numero, fichier in registres:
        for ligne, r in enumerate(lire_csv(fichier), 2):
            parent = next((v for k, v in r.items() if k.startswith("piste_du_tour_") and v), "")
            ident = r.get("id") or r.get("piste") or r.get("piste_origine") or parent
            if not ident:
                raise ValueError(f"{fichier}, ligne {ligne} : identifiant de piste manquant")
            entree = pistes.setdefault(ident, {"piste": ident, "tours": [], "parents": []})
            if numero not in entree["tours"]:
                entree["tours"].append(numero)
            if parent and parent != ident and parent not in entree["parents"]:
                entree["parents"].append(parent)
            # Ces renseignements descriptifs sont parfois omis dans un tour de suivi.
            for champ in ("ensemble", "cible", "origine", "priorite"):
                if r.get(champ):
                    entree[champ] = r[champ]
            suite = (r.get("prochaine_verification") or r.get("verification_a_mener")
                     or r.get("travail_et_critere", ""))
            entree.update(
                cote_signalee=r.get("cote_locale", ""),
                etat=r.get("etat", ""),
                prochaine_verification=suite,
                source=r.get("source", ""),
                dernier_registre=fichier,
            )
    colonnes = ["piste", "ensemble", "priorite", "origine", "cible", "pistes_parentes", "cote_signalee",
                "etat", "prochaine_verification", "source", "dernier_registre", "tours_sources"]
    sortie = io.StringIO(newline="")
    writer = csv.DictWriter(sortie, colonnes, lineterminator="\n", extrasaction="ignore")
    writer.writeheader()
    for ident in sorted(pistes):
        entree = pistes[ident]
        writer.writerow(dict(entree, pistes_parentes=" / ".join(entree["parents"]), tours_sources=" / ".join(entree["tours"])))
    return sortie.getvalue().encode("utf-8-sig"), len(pistes)


class CatalogueHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ancres = Counter()
        self.liens = []

    def handle_starttag(self, tag, attrs):
        attributs = dict(attrs)
        if attributs.get("id"):
            self.ancres[attributs["id"]] += 1
        if tag == "a" and attributs.get("href"):
            self.liens.append(attributs["href"])


def catalogue_html(cotes, fichiers):
    contenu = Path("index.html").read_text(encoding="utf-8")
    effectifs = {"unites": len(cotes), "fichiers": sum(p.startswith("fonds/") for p in fichiers)}
    for nom, nombre in effectifs.items():
        balise = f'<span data-total="{nom}">'
        contenu, n = re.subn(re.escape(balise) + r"\d+</span>", f"{balise}{nombre}</span>", contenu)
        if n != 1:
            raise ValueError(f"index.html : compteur {nom} absent ou répété")
    html = CatalogueHTML()
    html.feed(contenu)
    for cote in cotes:
        if html.ancres[cote] != 1:
            raise ValueError(f"index.html : la cote {cote} doit avoir une ancre unique")
    for lien in html.liens:
        u = urlsplit(lien)
        if u.scheme or u.netloc:
            continue
        cible = unquote(u.path)
        if cible and cible not in fichiers and not Path(cible).is_dir():
            raise ValueError(f"index.html : cible locale absente {lien}")
        if cible in ("", "index.html") and u.fragment and not html.ancres[unquote(u.fragment)]:
            raise ValueError(f"index.html : ancre absente {lien}")
    return contenu.encode()


def lire_sommes(nom):
    resultats = {}
    for ligne in Path(nom).read_text(encoding="utf-8-sig").splitlines():
        empreinte, chemin = ligne.split("  ", 1)
        if chemin in resultats:
            raise ValueError(f"{nom} : chemin répété {chemin}")
        resultats[chemin] = empreinte
    return resultats


def empreinte(chemin):
    h = hashlib.sha256()
    with open(chemin, "rb") as fichier:
        for bloc in iter(lambda: fichier.read(1024 * 1024), b""):
            h.update(bloc)
    return h.hexdigest()


def valider_fonds(dossiers, sommes):
    manifest = lire_csv("manifest-fichiers.csv")
    vus = set()
    for r in manifest:
        chemin = r["chemin"]
        if r["id"] not in dossiers or not chemin.startswith(dossiers[r["id"]].rstrip("/") + "/"):
            raise ValueError(f"Manifeste : rattachement inconnu pour {chemin}")
        if chemin in vus or r["sha256"] != sommes.get(chemin) or int(r["octets"]) != Path(chemin).stat().st_size:
            raise ValueError(f"Manifeste : vérifier le chemin, la taille et l’empreinte de {chemin}")
        vus.add(chemin)
    for fichier in sommes:
        if fichier.startswith("fonds/") and Path(fichier).name == SOMMES:
            for chemin, valeur in lire_sommes(fichier).items():
                cible = (Path(fichier).parent / chemin).as_posix()
                if sommes.get(cible) != valeur:
                    raise ValueError(f"{fichier} : empreinte différente pour {chemin}")


def enregistrer(nom, contenu):
    p = Path(nom)
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, temporaire = tempfile.mkstemp(dir=p.parent)
    try:
        with os.fdopen(fd, "wb") as fichier:
            fichier.write(contenu)
        os.chmod(temporaire, (p.stat().st_mode & 0o777) if p.exists() else 0o644)
        os.replace(temporaire, p)
    finally:
        Path(temporaire).unlink(missing_ok=True)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--ecrire", action="store_true", help="actualiser les index et les empreintes des fichiers suivis par Git")
    args = cli.parse_args()
    os.chdir(ROOT)
    suivis = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
    fichiers = set(filter(None, suivis)) | {COTES, PISTES}
    registres = []
    for nom in fichiers:
        match = re.fullmatch(r"registre-tour-(\d{2,})\.csv", nom)
        if match:
            registres.append((match[1], nom))
    registres.sort(key=lambda item: int(item[0]))
    documents = lire_csv("inventaire-documents.csv")
    dossiers = {r["id"]: r["dossier"] for r in documents}
    if len(dossiers) != len(documents) or "" in dossiers:
        raise ValueError("Inventaire : cote absente ou répétée")
    for dossier in dossiers.values():
        if not Path(dossier).is_dir():
            raise ValueError(f"Inventaire : dossier absent {dossier}")
    tableau, total = index_pistes(registres)
    sorties = {COTES: index_cotes(documents, fichiers), PISTES: tableau, "index.html": catalogue_html(dossiers, fichiers)}
    anterieures = lire_sommes(SOMMES)
    chemins = fichiers - {SOMMES}
    ordre = [p for p in anterieures if p in chemins] + sorted(chemins - anterieures.keys())
    sommes = {p: hashlib.sha256(sorties[p]).hexdigest() if p in sorties else empreinte(p) for p in ordre}
    valider_fonds(dossiers, sommes)
    sorties[SOMMES] = "".join(f"{h}  {p}\n" for p, h in sommes.items()).encode()
    differences = [nom for nom, contenu in sorties.items() if not Path(nom).exists() or Path(nom).read_bytes() != contenu]
    if differences and not args.ecrire:
        raise ValueError("À actualiser : " + ", ".join(differences))
    for nom in differences:
        enregistrer(nom, sorties[nom])
    print(f"{len(documents)} cotes, {total} pistes, {len(sommes)} fichiers contrôlés.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as err:
        sys.exit(str(err))
