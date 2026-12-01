# Collection personnelle chiffrée

Les dix archives de Dani sont sauvegardées dans ce dossier. Chaque ZIP restitue les mêmes octets que son exemplaire privé et contient le document chiffré, ses instructions d’ouverture et ses empreintes. Quatre ZIP se téléchargent d’un seul tenant. Les fichiers plus grands sont répartis en fragments numérotés.

| Lot | Contenu | Fichiers dans le dépôt | Taille du ZIP restitué |
| --- | --- | --- | ---: |
| `B06` | Deux photographies de la dépêche de William Perwich | [Perwich.zip](B06/Perwich.zip) | 134 375 octets |
| `B07` | Montage des cinq lignes de la lettre de Marie-Antoinette au comte de Fersen | [Fersen.zip](B07/Fersen.zip) | 220 794 octets |
| `I04-I05` | Articles de Richard Carrington et de Richard Hodgson sur l’observation solaire de 1859 | [Soleil-1859.zip](I04-I05/Soleil-1859.zip) | 450 626 octets |
| `J03` | Volume de la Médiathèque Valais contenant l’étude de J. Mercier sur les clarisses | [5 fragments](J03/) | 54 284 407 octets |
| `J04` | Sources d’étude des douze pistes à accès encadré | [10 fragments](J04/) | 104 501 624 octets |
| `K02` | Trois lexiques kusunda | [Lexiques-kusunda.zip](K02/Lexiques-kusunda.zip) | 1 757 768 octets |
| `S08-Gyani` | Archives sonores de Gyani Maiya | [39 fragments](S08/Gyani/) | 440 307 581 octets |
| `S08-Kamala-1` | Archives sonores de Kamala, première partie du dépôt privé | [30 fragments](S08/Kamala/1-sur-3/) | 338 564 515 octets |
| `S08-Kamala-2` | Archives sonores de Kamala, deuxième partie du dépôt privé | [30 fragments](S08/Kamala/2-sur-3/) | 338 564 515 octets |
| `S08-Kamala-3` | Archives sonores de Kamala, troisième partie du dépôt privé | [30 fragments](S08/Kamala/3-sur-3/) | 338 564 513 octets |

## Télécharger et vérifier

Avec Git et Python 3.8 ou ultérieur, ces commandes téléchargent le dossier de sauvegarde et vérifient les SHA-256 de chaque fragment et des dix archives complètes.

```sh
git clone --filter=blob:none --sparse https://github.com/danielfebrero/bibliotheque-imperiale.git
cd bibliotheque-imperiale
git sparse-checkout set collection-personnelle-chiffree
python3 collection-personnelle-chiffree/restaurer.py --verifier
```

Pour écrire les dix ZIP avec leurs noms d’origine dans le dossier de ton choix, ou pour restituer un seul lot, utiliser par exemple l’une de ces commandes.

```sh
python3 collection-personnelle-chiffree/restaurer.py --sortie ../archives-chiffrees
python3 collection-personnelle-chiffree/restaurer.py --sortie ../archives-chiffrees --lot J03
```

Le [manifeste](manifeste.csv) donne le chemin, l’ordre, la taille et l’empreinte des fragments, ainsi que l’empreinte du ZIP d’origine. Pour effectuer une restauration manuelle, concaténer en mode binaire les fragments d’un même lot dans l’ordre de la colonne `partie`, puis comparer le résultat à `sha256_archive`.

## Ouvrir les documents

Après restitution du ZIP, suivre son fichier `LIRE-MOI` sur l’ordinateur qui détient la clé privée de Dani. Pour Kamala, restituer d’abord les trois ZIP nommés dans le tableau. Déchiffrer ensuite le contenu de chacun et réunir les trois parties audio dans l’ordre indiqué dans leur notice. La clé privée et les liens de l’espace personnel restent auprès de Dani.

[Notices et provenance des pièces dans l’atlas](../ATLAS.md#collection-personnelle-chiffrée)
