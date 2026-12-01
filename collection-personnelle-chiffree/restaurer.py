"""Vérifier et restituer les archives de la collection personnelle chiffrée."""

import argparse
import csv
import hashlib
import os
import tempfile
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def destination_deja_verifiee(cible, taille, attendu):
    if not cible.exists():
        return False
    h = hashlib.sha256()
    with cible.open('rb') as fichier:
        for bloc in iter(lambda: fichier.read(1024 * 1024), b''):
            h.update(bloc)
    if cible.stat().st_size != taille or h.hexdigest() != attendu:
        raise ValueError(f'{cible} existe avec un contenu différent')
    return True


def verifier_ou_restaurer(lot, parties, destination):
    parties.sort(key=lambda p: int(p['partie']))
    reference = parties[0]
    nom = reference['nom_archive']
    taille = int(reference['octets_archive'])
    attendu = reference['sha256_archive']
    if Path(nom).name != nom or not nom.endswith('.zip'):
        raise ValueError(f'{lot} : nom d’archive invalide')
    cible = destination / nom if destination else None
    deja_restitue = cible is not None and destination_deja_verifiee(cible, taille, attendu)
    temporaire = None
    total = 0
    archive = hashlib.sha256()
    try:
        if cible and not deja_restitue:
            temporaire = tempfile.NamedTemporaryFile(dir=destination, prefix='.restauration-', delete=False)
        for numero, partie in enumerate(parties, start=1):
            if (int(partie['partie']) != numero or partie['nom_archive'] != nom or
                    partie['sha256_archive'] != attendu or int(partie['octets_archive']) != taille):
                raise ValueError(f'{lot} : ordre ou référence incohérents dans le manifeste')
            path = (ROOT / partie['chemin']).resolve()
            if ROOT not in path.parents:
                raise ValueError(f'{lot} : chemin de partie invalide')
            empreinte = hashlib.sha256()
            nb = 0
            with path.open('rb') as fichier:
                for bloc in iter(lambda: fichier.read(1024 * 1024), b''):
                    nb += len(bloc)
                    empreinte.update(bloc)
                    archive.update(bloc)
                    if temporaire:
                        temporaire.write(bloc)
            if nb != int(partie['octets_partie']) or empreinte.hexdigest() != partie['sha256_partie']:
                raise ValueError(f'{lot} : intégrité incorrecte pour {partie["chemin"]}')
            total += nb
        if total != taille or archive.hexdigest() != attendu:
            raise ValueError(f'{lot} : l’archive complète ne correspond pas au manifeste')
        if temporaire:
            temporaire.flush()
            os.fsync(temporaire.fileno())
            temporaire.close()
            if not destination_deja_verifiee(cible, taille, attendu):
                os.replace(temporaire.name, cible)
    finally:
        if temporaire:
            temporaire.close()
            Path(temporaire.name).unlink(missing_ok=True)
    print(f'{lot} · {nom} · {total} octets · SHA-256 vérifié')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verifier', action='store_true', help='contrôler les archives sans créer de fichier')
    mode.add_argument('--sortie', type=Path, help='dossier où restituer les ZIP chiffrés')
    parser.add_argument('--lot', help='limiter le contrôle ou la restauration à un lot du manifeste')
    args = parser.parse_args()
    lots = defaultdict(list)
    with (ROOT / 'manifeste.csv').open(encoding='utf-8-sig', newline='') as fichier:
        for ligne in csv.DictReader(fichier):
            lots[ligne['lot']].append(ligne)
    if args.lot and args.lot not in lots:
        parser.error('lot inconnu : ' + args.lot)
    if args.sortie:
        args.sortie.mkdir(parents=True, exist_ok=True)
    for lot in ([args.lot] if args.lot else sorted(lots)):
        verifier_ou_restaurer(lot, lots[lot], args.sortie)


if __name__ == '__main__':
    try:
        main()
    except (OSError, KeyError, ValueError) as erreur:
        raise SystemExit(str(erreur))
