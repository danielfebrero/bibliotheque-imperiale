# Verser une pièce et tenir le catalogue

## Identifier le témoin

Chercher d’abord le titre, le dépositaire et sa cote dans l’[inventaire principal](inventaire-documents.csv), les [versements complémentaires](README.md#versements-complémentaires) et l’[index des pistes](catalogue/pistes.csv). Une nouvelle photographie ou un nouveau format d’un témoin déjà versé peut rejoindre son dossier. Une autre édition, un autre exemplaire ou une autre branche exige une référence explicite. P22 désigne à la fois une piste sur les spécimens et la planche de Darwin entrée au fonds. La pièce conserve cette cote historique.

Pour une pièce localisée, indiquer l’institution, sa cote, un lien pérenne, la version et les folios, pages ou vues effectivement lus et copiés. Consigner séparément les lacunes du témoin et celles de la copie. Pour un document recherché, reporter dans le registre du tour la preuve de son existence et la prochaine vérification. Pour une existence incertaine, indiquer ce qui permettrait de la confirmer. Les règles de copie personnelle et de diffusion figurent dans l’[atlas](ATLAS.md).

## Choisir le fichier à modifier

| Événement | Source à éditer |
| --- | --- |
| Pièce versée ou complément à une pièce | Notice dans `fonds/`, [inventaire des unités](inventaire-documents.csv) et [manifeste des fichiers](manifest-fichiers.csv). Relever la version, la provenance, la taille et le SHA-256. Pour des fragments, indiquer aussi l’ordre et l’empreinte du fichier reconstitué. |
| Piste nouvelle ou réexaminée | Registre CSV du tour. Réutiliser l’identifiant d’une piste qui se poursuit. Lorsqu’une piste en ouvre une autre, lui donner son propre identifiant et citer la piste parente. Conserver les états antérieurs dans leurs registres. |
| Nouveau tour | Nomenclature, registre du tour, [journal](JOURNAL.md) et tableau des tours dans l’[accueil](README.md). Pour une nouvelle unité, ajouter une notice au [catalogue hors ligne](index.html) avec sa cote comme ancre. |
| Changement de preuve ou de conservation dans le périmètre de l’atlas | Mettre en concordance la Page du laboratoire et [ATLAS.md](ATLAS.md). Sur GitHub, une copie réservée à l’usage personnel est représentée par ses métadonnées publiables et son état de conservation. |

Le registre de synthèse reprend les champs de la dernière observation pour l’état, la cote signalée, la source et le contrôle suivant. Pour l’intitulé, la cible, l’origine ou la priorité, il reprend la dernière valeur renseignée. Les colonnes `pistes_parentes`, `tours_sources` et `dernier_registre` permettent de remonter aux observations. Une cote signalée peut désigner une pièce de comparaison. Le statut de conservation se lit dans la notice correspondante.

## Régénérer et vérifier

Dans un clone Git complet, ajouter d’abord à l’index Git les nouveaux fichiers destinés à la publication. Le script utilise uniquement Python 3 et Git. Depuis la racine du dépôt, ces commandes reconstruisent les index puis vérifient leur concordance.

```sh
python3 outils/catalogue.py --ecrire
python3 outils/catalogue.py
git diff HEAD --stat
```

Le script produit [l’index des cotes](catalogue/cotes.md), [l’index des pistes](catalogue/pistes.csv) et [les empreintes](SHA256SUMS). Il compare les copies aux tailles et aux empreintes des manifestes, vérifie les liens locaux du catalogue HTML et la présence de chaque cote dans celui-ci. Examiner la différence, inclure les fichiers régénérés dans le même commit et citer ce commit dans le suivi du versement. Pour contrôler une copie extraite sans Git, exécuter `sha256sum -c SHA256SUMS` ou, sur macOS, `shasum -a 256 -c SHA256SUMS`.
