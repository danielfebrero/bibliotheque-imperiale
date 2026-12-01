# B06 · William Perwich à Lord Arlington · la dépêche chiffrée de Paris

Paris, 9 avril 1670, nouveau style. William Perwich écrit à Henry Bennet, Lord Arlington. The National Archives (Kew) conservent la dépêche dans les State Papers Foreign, France. La publication porte la cote SP 78/129, f. 180r. L’agent y mêle nouvelles publiques, plaintes de marchands et renseignements de cour. [Catalogue SP 78/129](https://discovery.nationalarchives.gov.uk/details/r/C4539746) · [Lire la dépêche en français](lecture-fr.md)

## Retrouver le passage absent de l’édition imprimée

Dans l’édition de M. Beryl Curran (*The Despatches of William Perwich*, Camden Third Series, vol. V, Londres, 1903), la p. 83 passe des projets de fortifications aux marchands de Jersey et Guernesey. Le lecteur peut vérifier sur cette même page l’endroit où disparaît le paragraphe chiffré. La préface explique pourquoi l’édition omet les passages demeurés chiffrés. L’extrait conserve les pages imprimées viii, 82 et 83, soit les vues PDF 12, 106 et 107 sur 388. Le rendu de chaque page a été comparé à celui de la numérisation source. [Extrait de l’édition](Curran-1903-avant-propos-et-depeche.pdf) · [Volume numérisé intégral](https://upload.wikimedia.org/wikipedia/commons/2/2a/The_despatches_of_William_Perwich%2C_English_agent_in_Paris%2C_1669-1677%2C_preserved_in_the_foreign_state_papers_of_the_Public_record_office%2C_London%3B_%28IA_despatchesofwill00perwrich%29.pdf)

Ruth Selman publie le cryptogramme en août 2025. En septembre, Matthew Brown d’une part, Norbert Biermann, George Lasry et Satoshi Tomokiyo d’autre part parviennent indépendamment à le lire. Les National Archives rendent leurs résultats publics le 14 octobre. La contribution de ce versement est la collation des témoins et la possibilité de remonter de chacun des 414 signes lus à sa case dans le tableau d’août. [Présentation du manuscrit](https://www.nationalarchives.gov.uk/explore-the-collection/the-collection-blog/undeciphered-letter-from-louis-xivs-france/) · [Compte rendu du déchiffrement](https://www.nationalarchives.gov.uk/explore-the-collection/the-collection-blog/secret-diplomatic-message-deciphered-after-350-years/) · [Récit de Satoshi Tomokiyo](https://cryptiana.blogspot.com/2025/09/)

## Pièces à consulter

| Fichier | Contenu |
|---|---|
| [Cryptogramme](cryptogramme.tsv) | Les 22 lignes et 27 colonnes du tableau HTML des National Archives, avec ses 500 cases renseignées. Les tabulations conservent les positions vides, les abréviations, les nombres et la ponctuation. |
| [Lecture avec coordonnées](lecture.tsv) | Une ligne par signe. Les quatre colonnes donnent son rang de lecture, la ligne et la colonne sources et le signe strictement recopié. |
| [Ordre de lecture exécutable](relire.py) | Applique l’ordre publié aux lignes 2 à 21. Vingt rangées de 20 signes, puis 14 signes, donnent 414 cases distinctes. Les 86 autres cases renseignées restent disponibles dans le cryptogramme source. |
| [Passages en clair](passages-en-clair.txt) | Transcriptions partielles en anglais qui accompagnent les deux images des Archives. |
| [Lecture française et collation](lecture-fr.md) | Résumé du renseignement, repérage de l’omission dans l’édition imprimée et renvoi aux signes numériques. |
| [Édition de 1903](Curran-1903-avant-propos-et-depeche.pdf) | Trois pages du témoin imprimé dans leur mise en page originale. |

Depuis ce dossier, le contrôle se fait avec Python 3 et les utilitaires usuels. La seconde commande compare les fichiers octet par octet.

```sh
python3 relire.py > /tmp/perwich-lecture.tsv
cmp /tmp/perwich-lecture.tsv lecture.tsv
```

La table de départ est la transcription de Selman. L’ordre appliqué est celui de la reconstruction publiée dans le dossier *Perwich* de Daniel Bourdeau. Elle fixe sa propre convention pour les signes de remplissage. Certaines lettres de l’état d’août produisent des mots déformés, et le sens des nombres reste une question distincte. La relecture conserve les désaccords. [Capture du tableau source](https://web.archive.org/web/20260718220216id_/https://www.nationalarchives.gov.uk/explore-the-collection/the-collection-blog/undeciphered-letter-from-louis-xivs-france/) · [Ordre publié, révision figée](https://github.com/dbourdeau/cyphersolver/blob/648309e85b8ae0c3dce23825a54c4b3b06148849/targets/perwich/NOTES.md) · [Transcription distincte de Tomokiyo](https://cryptiana.web.fc2.com/code/perwich.txt)

## Fac-similés et crédits

Les deux vues d’étude des National Archives ont été contrôlées dans leur version JPEG de 900 × 600 pixels. Les liens ci-dessous ouvrent leurs notices. Les empreintes identifient les fichiers de diffusion préservés dans la copie d’étude.

| Vue | SHA-256 du JPEG |
|---|---|
| [Premier côté](https://www.nationalarchives.gov.uk/image/fd0121a6-b71d-472f-b1db-eb8db6476484/) | `7d7a6660431545e33ed0bd21029fe446b2945ed23eb5180c51b93b62300de4af` |
| [Deuxième côté](https://www.nationalarchives.gov.uk/image/6b9f1702-46d4-48e0-921f-69cae5cd1e41/) | `2bd90771fbebefdaf5302e043aba91269812201d6270c23c7ee48409c9b30541` |

Crédit du manuscrit et des transcriptions de la table et des passages en clair : The National Archives, SP 78/129, f. 180r, Ruth Selman, 2025. Contient des informations du secteur public britannique sous Open Government Licence v3.0. Les Archives précisent les conditions propres à la publication des images. L’édition imprimée de 1903 est reproduite d’après l’exemplaire numérisé diffusé par Internet Archive et Wikimedia Commons. [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) · [Conditions des National Archives](https://www.nationalarchives.gov.uk/terms-and-conditions/copyright/)

[registre des pistes](../../catalogue/pistes.csv)

**Conservation personnelle · 1er décembre 2026.** Les deux JPEG de la copie d’étude ont été ouverts. Leurs dimensions et leurs empreintes correspondent au tableau ci-dessus. Les deux vues sont classées dans la « Collection personnelle chiffrée ».

La sauvegarde du lot `B06` est disponible dans la [Collection personnelle chiffrée](../../collection-personnelle-chiffree/README.md).
