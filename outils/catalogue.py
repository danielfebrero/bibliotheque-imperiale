"""Reconstruire les collections et les index, puis vérifier le fonds hors ligne."""

import argparse
import csv
import hashlib
import io
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from html.parser import HTMLParser
from itertools import groupby
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
COTES = "catalogue/cotes.md"
PISTES = "catalogue/pistes.csv"
SOMMES = "SHA256SUMS"
COPIES = "catalogue/copies-locales.csv"


def lire_csv(nom):
    with open(nom, encoding="utf-8-sig", newline="") as fichier:
        return list(csv.DictReader(fichier))


def cellule(texte):
    return " ".join(texte.splitlines()).replace("|", r"\|")


def slug(titre):
    lettres = "".join(c for c in unicodedata.normalize("NFKD", titre) if not unicodedata.combining(c))
    return re.sub(r"[\W_]+", "-", lettres.casefold()).strip("-")


def notice_locale(r, fichiers):
    dossier = r["dossier"].rstrip("/")
    individuelle = f"{dossier}/{r['id']}.md"
    chemin = individuelle if individuelle in fichiers else f"{dossier}/README.md"
    if chemin not in fichiers:
        raise ValueError(f"{r['id']} : notice locale absente ({chemin})")
    return quote(chemin, safe="/")


def tableau_pieces(documents, fichiers, racine):
    lignes = ["| Cote | Document | Date | Référence |", "| --- | --- | --- | --- |"]
    for r in sorted(documents, key=lambda x: x["id"]):
        source = quote(r["notice"], safe=":/?%&=+#,@;~!$'*")
        titre = cellule(r["titre"]).replace("[", r"\[").replace("]", r"\]")
        chemin = notice_locale(r, fichiers)
        lignes.append(f"| {r['id']} | [{titre}]({racine}{chemin}) | {cellule(r['date_document'])} | [Notice]({source}) |")
    return lignes


def index_cotes(documents, fichiers):
    lignes = [
        "# Index des cotes", "",
        f"Les {len(documents)} unités de l’inventaire principal sont classées par cote. "
        "Le titre mène à la notice locale et la dernière colonne à la référence citée dans l’inventaire.", "",
        "[Collections par sujet](README.md) · [Inventaire détaillé](../inventaire-documents.csv) · [Pistes](pistes.csv)",
    ]
    for lettre, groupe in groupby(sorted(documents, key=lambda r: r["id"]), key=lambda r: r["id"][0]):
        lignes.extend(["", f"## {lettre}", "", *tableau_pieces(groupe, fichiers, "../")])
    return ("\n".join(lignes) + "\n").encode()


def inserer_tableau(nom, tableau, modele):
    debut, fin = "<!-- catalogue:debut -->", "<!-- catalogue:fin -->"
    p = Path(nom)
    source = p.read_text(encoding="utf-8") if p.exists() else modele
    if source.count(debut) != 1 or source.count(fin) != 1 or source.index(fin) < source.index(debut):
        raise ValueError(f"{nom} : bornes du tableau absentes ou ambiguës")
    avant = source.split(debut, 1)[0]
    apres = source.split(fin, 1)[1]
    return (avant + debut + "\n\n" + "\n".join(tableau) + "\n\n" + fin + apres).encode()


def index_collections(documents, fichiers):
    groupes = defaultdict(list)
    for r in documents:
        domaine = r["domaine"].strip()
        if not domaine:
            raise ValueError(f"{r['id']} : domaine absent dans l’inventaire")
        groupes[domaine].append(r)
    sorties = {}
    accueil = ["| Collection | Unités sur main |", "| --- | ---: |"]
    bornes = "<!-- catalogue:debut -->\n<!-- catalogue:fin -->"
    for domaine, pieces in sorted(groupes.items()):
        fichier = slug(domaine) + ".md"
        nom = "catalogue/collections/" + fichier
        if nom in sorties:
            raise ValueError(f"Nom de collection ambigu : {nom}")
        modele = f"# {domaine}\n\n[Toutes les collections](../README.md)\n\n{bornes}\n"
        sorties[nom] = inserer_tableau(nom, tableau_pieces(pieces, fichiers, "../../"), modele)
        accueil.append(f"| [{domaine}](collections/{fichier}) | {len(pieces)} |")
    accueil.append(f"| **Total** | **{len(documents)}** |")
    sorties["catalogue/README.md"] = inserer_tableau("catalogue/README.md", accueil, "# Collections\n\n" + bornes + "\n")
    return sorties


def index_pistes():
    pistes = {}
    observations = {}
    for ligne, r in enumerate(lire_csv("catalogue/observations.csv"), 2):
        m = re.fullmatch(r"OBS-([0-9]+)", r["observation"])
        if not m or not r["piste"] or int(m[1]) in observations:
            raise ValueError(f"Registre des observations, ligne {ligne} : identifiant absent ou répété")
        observations[int(m[1])] = r
    for _, r in sorted(observations.items()):
        ident = r["piste"]
        entree = pistes.setdefault(ident, {"piste": ident, "observations": [], "parents": []})
        entree["observations"].append(r["observation"])
        parent = r["piste_parente"]
        if parent and parent not in entree["parents"]:
            entree["parents"].append(parent)
        for champ in ("ensemble", "cible", "origine", "priorite"):
            if r[champ]:
                entree[champ] = r[champ]
        for champ in ("cote_signalee", "etat", "prochaine_verification", "source"):
            entree[champ] = r[champ]
        entree["derniere_observation"] = r["observation"]
    colonnes = ["piste", "ensemble", "priorite", "origine", "cible", "pistes_parentes", "cote_signalee",
                "etat", "prochaine_verification", "source", "derniere_observation", "observations_sources"]
    sortie = io.StringIO(newline="")
    writer = csv.DictWriter(sortie, colonnes, lineterminator="\n", extrasaction="ignore")
    writer.writeheader()
    for ident in sorted(pistes):
        entree = pistes[ident]
        writer.writerow(dict(entree, pistes_parentes=" / ".join(entree["parents"]),
                             observations_sources=" / ".join(entree["observations"])))
    return sortie.getvalue().encode("utf-8-sig"), len(pistes)


class CatalogueHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ancres = Counter()
        self.liens = []
        self.sections = []
        self.domaines = {}

    def handle_starttag(self, tag, attrs):
        attributs = dict(attrs)
        if tag == "section":
            parent = self.sections[-1] if self.sections else None
            self.sections.append(attributs.get("data-domaine") or parent)
        if tag == "article" and attributs.get("id"):
            self.domaines[attributs["id"]] = self.sections[-1] if self.sections else None
        if attributs.get("id"):
            self.ancres[attributs["id"]] += 1
        if tag == "a" and attributs.get("href"):
            self.liens.append(attributs["href"])

    def handle_endtag(self, tag):
        if tag == "section" and self.sections:
            self.sections.pop()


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
    for cote, domaine in cotes.items():
        if html.ancres[cote] != 1:
            raise ValueError(f"index.html : la cote {cote} doit avoir une ancre unique")
        if html.domaines.get(cote) != slug(domaine):
            raise ValueError(f"index.html : {cote} doit figurer dans la collection « {domaine} »")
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


def etat_copies(documents, fichiers):
    """Compter les objets documentaires et contrôler les originaux fractionnés."""
    manifest = lire_csv("manifest-fichiers.csv")
    objets = defaultdict(set)
    segments = defaultdict(dict)
    for r in manifest:
        chemin = r["chemin"]
        role = r["role"]
        m = re.fullmatch(r"(.+)\.part-?(\d+)", chemin)
        if m:
            objet, numero = m[1], int(m[2])
            if numero in segments[objet]:
                raise ValueError(f"Numéro de fragment répété dans {objet}")
            segments[objet][numero] = chemin
        elif role.startswith(("pièce", "version officielle", "fichier de numérisation",
                              "témoin imprimé", "face portant", "revers du pli",
                              "édition scientifique", "transcription du tableau", "transcription d’une édition")):
            objet = chemin
        else:
            continue
        if chemin not in fichiers or int(r["octets"]) <= 0:
            raise ValueError(f"Contenu documentaire absent ou vide : {chemin}")
        with open(chemin, "rb") as f:
            if f.read(80).startswith(b"version https://git-lfs.github.com/spec/v1"):
                raise ValueError(f"Le fichier de {r['id']} est un pointeur Git LFS : {chemin}")
        objets[r["id"]].add(objet)

    controles = lire_csv("catalogue/reassemblages.csv")
    if len(controles) != len(segments) or {r["objet"] for r in controles} != segments.keys():
        raise ValueError("Vérifier la liste des originaux dans catalogue/reassemblages.csv")
    for r in controles:
        objet = r["objet"]
        parts = segments[objet]
        if (objet not in objets[r["cote"]] or r["notice"] not in fichiers or
                sorted(parts) != list(range(1, int(r["fragments"]) + 1))):
            raise ValueError(f"Référence ou séquence de fragments incorrecte : {objet}")
        digest = hashlib.sha256()
        taille = 0
        for numero in sorted(parts):
            with open(parts[numero], "rb") as f:
                for bloc in iter(lambda: f.read(1024 * 1024), b""):
                    digest.update(bloc)
                    taille += len(bloc)
        if taille != int(r["octets"]) or digest.hexdigest() != r["sha256"]:
            raise ValueError(f"L’original réassemblé ne correspond pas au bordereau : {objet}")

    sortie = io.StringIO(newline="")
    auteur = csv.writer(sortie, lineterminator="\n")
    auteur.writerow(("cote", "branche", "depositaire", "reference", "version_conservee",
                     "objets_documentaires_publics", "dont_reassembles", "copie_privee_verifiee_le", "notice_locale"))
    for r in sorted(documents, key=lambda x: x["id"]):
        pieces = objets[r["id"]]
        privee = r.get("copie_privee_verifiee_le", "")
        if privee:
            date.fromisoformat(privee)
        if not pieces and not privee:
            raise ValueError(f"{r['id']} : aucune pièce publique ni vérification datée d’une copie privée")
        auteur.writerow((r["id"], "main", r["producteur_ou_fonds"], r["cote"], r["version"],
                         len(pieces), sum(p in segments for p in pieces), privee, notice_locale(r, fichiers)))
    return sortie.getvalue().encode("utf-8-sig")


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
    fichiers = set(filter(None, suivis)) | {COTES, PISTES, COPIES}
    documents = lire_csv("inventaire-documents.csv")
    dossiers = {r["id"]: r["dossier"] for r in documents}
    if len(dossiers) != len(documents) or "" in dossiers:
        raise ValueError("Inventaire : cote absente ou répétée")
    for dossier in dossiers.values():
        if not Path(dossier).is_dir():
            raise ValueError(f"Inventaire : dossier absent {dossier}")
    notices = [notice_locale(r, fichiers) for r in documents]
    if len(set(notices)) != len(notices):
        raise ValueError("Plusieurs cotes partagent une notice : ajouter une fiche COTE.md dans le dossier commun.")
    domaines = {r["id"]: r["domaine"] for r in documents}
    tableau, total = index_pistes()
    sorties = index_collections(documents, fichiers)
    fichiers.update(sorties)
    sorties.update({COTES: index_cotes(documents, fichiers), PISTES: tableau, COPIES: etat_copies(documents, fichiers),
                    "index.html": catalogue_html(domaines, fichiers)})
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
