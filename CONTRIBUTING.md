# Ajouter une pièce ou poursuivre une recherche

## Identifier la pièce

Chercher le titre, le dépositaire et sa référence dans les [collections par sujet](catalogue/README.md), l’[index des cotes](catalogue/cotes.md) et les [versements complémentaires](README.md#versements-complémentaires). Une autre vue d’un même témoin peut rejoindre sa notice. Pour des exemplaires distincts ou une cote utilisée sur deux branches, préciser le dépositaire, la référence stable et la branche.

## Mettre à jour la collection

| Situation | Où écrire |
| --- | --- |
| Pièce localisée et versée | Ranger la pièce dans `fonds/COTE-sujet/` et décrire la copie dans le `README.md` de ce dossier. Indiquer la cote, le dépositaire, les pages effectivement lues, la version copiée, les lacunes et les droits. Dans l’[inventaire](inventaire-documents.csv), inscrire une ligne par cote et renseigner le champ `domaine` avec le sujet de la collection. |
| Ensemble conservé sous une seule cote | Décrire ses composantes, leurs fichiers et leur ordre dans la notice de la cote. |
| Piste sans copie de la pièce | Inscrire l’observation au registre commun. Une [fiche de recherche](catalogue/recherches/README.md) peut réunir les sources et renvoyer à une pièce apparentée déjà versée. |
| Fichier conservé | Ajouter au [manifeste](manifest-fichiers.csv) son chemin, sa provenance, son rôle, sa taille et son SHA-256. Pour des fragments, documenter l’ordre et l’empreinte du fichier réassemblé. |
| Provenance ou découverte nouvelle | Compléter la notice thématique et le [journal daté](JOURNAL.md). Mettre en concordance l’[atlas](ATLAS.md) et la Page du laboratoire lorsque le statut ou la conservation d’une pièce de l’atlas change. |

L’étendue de la lecture, celle du témoin et celle de la copie se décrivent séparément. Sur le dépôt public, documenter la pièce par ses métadonnées publiables et son état de conservation. La [collection personnelle chiffrée](collection-personnelle-chiffree/README.md) accueille les octets de l’exemplaire chiffré et son manifeste de restauration.

## Consigner une observation

Ajouter une ligne au [registre commun](catalogue/observations.csv). Chaque observation reçoit un identifiant OBS unique et croissant. Conserver l’identifiant de la piste quand la recherche se poursuit. Renseigner la date lorsqu’elle est connue, la source, la cote éventuellement signalée, le fait constaté et la prochaine vérification. Pour une nouvelle piste issue d’une autre, citer l’identifiant parent. La colonne `reference_anterieure` permet de consulter à la ligne près les observations importées des anciens registres.

L’[index des pistes](catalogue/pistes.csv) reprend l’état, la cote signalée et l’action à mener de l’observation la plus récente. Pour l’intitulé, la cible, l’origine et la priorité, il reprend la dernière valeur renseignée. Les identifiants des observations permettent de relire toute la succession, y compris les résultats partiels ou contradictoires. P22 conserve ses deux usages documentés, la piste sur les spécimens et la cote de la planche de Darwin.

## Vérifier et publier

Dans un clone Git complet, ajouter d’abord à l’index Git les nouveaux fichiers destinés à la publication. Le catalogue hors ligne présente une fiche par cote sous le même sujet que l’inventaire. Les tableaux délimités par les commentaires `catalogue:debut` et `catalogue:fin` sont régénérés. Les notes éditoriales et les références de provenance se rédigent en dehors de ces tableaux.

```sh
python3 outils/catalogue.py --ecrire
python3 outils/catalogue.py
git diff HEAD --stat
```

Le script reconstruit les index, les tableaux des collections et les empreintes des fichiers suivis. Il vérifie les copies contre les manifestes et les liens locaux du catalogue HTML. Relire la différence et inclure les fichiers régénérés dans le même commit. Pour vérifier une copie extraite sans Git, exécuter `sha256sum -c SHA256SUMS` ou, sur macOS, `shasum -a 256 -c SHA256SUMS`.

Pour une pièce publique, inscrire au manifeste au moins un fichier portant le contenu du document, avec le rôle `pièce` ou le rôle de conservation approprié. Pour une pièce réservée, contrôler l’exemplaire dans l’espace privé puis renseigner `copie_privee_verifiee_le` dans l’inventaire (AAAA-MM-JJ). La notice et la licence seules constituent une piste. Pour chaque objet fractionné, renseigner [l’empreinte de l’original, sa taille et le nombre de fragments](catalogue/reassemblages.csv), puis ajouter les fragments au manifeste. Le contrôle vérifie leur ordre et recalcule le SHA-256 de l’original avant d’actualiser [l’état des copies](catalogue/copies-locales.csv). Garder en privé les fichiers réservés en clair, la clé privée et les liens de l’espace personnel. Pour chaque exemplaire personnel chiffré, employer le libellé « Collection personnelle chiffrée » dans la notice et le nom de l’archive. Conserver un exemplaire en privé et verser une sauvegarde chiffrée dans `collection-personnelle-chiffree/`. Vérifier que les fichiers d’accompagnement du ZIP sont publiables. Inscrire les tailles, l’ordre des parties et les SHA-256 dans le [manifeste des archives](collection-personnelle-chiffree/manifeste.csv). Télécharger la sauvegarde depuis la révision publiée et vérifier le SHA-256 du ZIP reconstitué contre celui de l’exemplaire privé.
