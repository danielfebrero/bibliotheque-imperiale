"""Reproduit la lecture mécanique du cryptogramme de Perwich du 9 avril 1670.

Usage : python3 relire.py > lecture.tsv
Les numéros de ligne et de colonne renvoient à cryptogramme.tsv, à partir de 1.
"""
import csv
from pathlib import Path
import sys

# Ordre publié dans les notes du dossier Perwich de dbourdeau/cyphersolver.
LIGNES = (15, 20, 19, 17, 18, 21, 16, 14, 2, 4, 3, 5, 6, 7, 13, 12, 11, 10, 9, 8)


def main():
    source = Path(__file__).with_name("cryptogramme.tsv")
    with source.open(encoding="utf-8", newline="") as fichier:
        grille = list(csv.reader(fichier, delimiter="\t"))
    if len(grille) != 22 or any(len(ligne) != 27 for ligne in grille):
        raise ValueError("Le tableau des National Archives doit compter 22 lignes de 27 cases.")

    sortie = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    sortie.writerow(("rang", "ligne_source", "colonne_source", "signe"))
    rang = 0
    for colonne in range(1, 22):
        lignes = LIGNES if colonne <= 20 else LIGNES[:14]
        for ligne in lignes:
            signe = grille[ligne - 1][colonne - 1]
            if not signe:
                raise ValueError(f"Case vide à la ligne {ligne}, colonne {colonne}.")
            rang += 1
            sortie.writerow((rang, ligne, colonne, signe))


if __name__ == "__main__":
    main()
