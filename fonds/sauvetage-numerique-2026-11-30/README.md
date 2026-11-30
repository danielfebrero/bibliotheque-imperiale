# Sauvetage numérique des vingt références

Versement du 30 novembre 2026 · Bibliothèque impériale.

**30 fichiers de conservation**  pour 148 072 875 octets, avec un [registre CSV](registre.csv) et des [empreintes SHA-256](SHA256SUMS). Les grands fichiers sont répartis en fragments réassemblables à l’identique.

Le **19 septembre 2027** est l’échéance annoncée pour les dossiers d’indemnisation des pensionnats autochtones au Canada. Chaque survivant peut demander son dossier et choisir sa conservation. [Consignes du CNVR](https://nctr.ca/archives-et-collections/documents-du-pei-ou-du-marc/?lang=fr)

## Inventaire

| Document | Versement ou piste | Étendue consultée ou conservée |
|---|---|---|
| [Dossiers d’indemnisation des pensionnats autochtones, Canada](01-pensionnats-canada/README.md) | Arrêt public archivé | Arrêt Fontaine consulté. Dossiers individuels confidentiels, préservation possible à l’initiative des survivants. |
| [Papyrus d’Herculanum PHerc. 172](02-pherc-172/README.md) | 55 images archivées | Deux rendus et les 53 JPEG de détection d’encre répertoriés. Volumes tomographiques référencés. |
| [Huit vidéos de terrain en kusunda, Népal](03-kusunda/README.md) | Métadonnées et trois lexiques conservés | Le dépôt des vidéos est à accès restreint. [Trois PDF du dépôt lexical ouvert](03-kusunda/README-lexiques.md) sont conservés à l’octet près. |
| [Manuscrits de la bibliothèque Mamma Haïdara, Tombouctou](04-tombouctou/README.md) | Fac-similé déjà au fonds | Catalogue HMML et notice du manuscrit consultés. WDL 9658 est déjà dans le dépôt. |
| [Correspondance de recherche d’Alexandre Grothendieck](05-grothendieck/README.md) | Inventaire et relais Web | Liasse 134-2 et description du fonds consultées. Correspondance non diffusée communicable sur demande. |
| [Carnet Delilah de Turing et Bayley](06-turing-bayley/README.md) | [Carnet intégral versé](../H03-turing-delilah/README.md) | Cote AMT/H/1/1. PDF de 47 pages sous Open Government Licence v3.0. |
| [Tirage annoté de la Photo 51, recto et verso](07-photo-51/README.md) | Notice et TIFF source repérés | Annotations transcrites par le dépositaire consultées. Tirage sous droit d’auteur. |
| [Brouillons de Vera Rubin sur la rotation des galaxies](08-vera-rubin/README.md) | Inventaire et cote | Inventaire consulté. Brouillons inédits à la Bibliothèque du Congrès. |
| [Données du Continuous Plankton Recorder Survey](09-plancton/README.md) | Trois jeux de données archivés | Deux ZIP Darwin Core intacts et un CSV restituable par décompression. |
| [Rapport interne Shell The Greenhouse Effect, 1988](10-shell-1988/README.md) | Fac-similé consulté et identifié | Couverture, table des matières et tableau 8 lus. Le fac-similé alternatif est identifié par son SHA-256. |
| [The Soviet “War Scare”, 1990](11-able-archer/README.md) | PDF officiel archivé | Fac-similé inaltéré des Archives nationales américaines. Déclassification partielle. |
| [Dossiers de la commission Valech I, Chili](12-valech/README.md) | Rapport public consulté | Rapport marqué œuvre protégée. Pièces déposées par les victimes sous secret. |
| [Dépositions originales de la commission Chega!, Timor-Leste](13-chega-timor-leste/README.md) | Rapport public et fonds localisés | Passage sur le choix des témoins et inventaire patrimonial consultés. |
| [Dossiers judiciaires des gacaca, Rwanda](14-gacaca/README.md) | Notice et dépositaire | Présentation du ministère et étude du dispositif d’archives consultées. |
| [Registres et rapports de la DDS, Tchad](15-habre-dds/README.md) | Copies attestées et jugement consulté | Environ 49 000 copies documentées après la découverte de 2001. Accès à la série intégrale à établir. |
| [Pièces du procès Mabo, Australie](16-mabo/README.md) | Fonds et décision repérés | Notice du fonds Keon-Cohen et description de la décision de 1992 consultées. |
| [Rushes de Shoah, Claude Lanzmann](17-shoah-lanzmann/README.md) | Catalogue et extraits publics repérés | Notice de l’ensemble et cote d’un entretien consultées. |
| [Diapositives de Segregation Story, Gordon Parks](18-gordon-parks/README.md) | Notice et sélection publique | Catalogue et légendes d’exposition consultés. La fondation gère les reproductions. |
| [Bandes d’Alan Lomax, Caraïbes orientales, 1962](19-alan-lomax/README.md) | Catalogue et copies institutionnelles repérés | Catalogues et présentations des éditions et dépôts consultés. |
| [The Prison Letters of Nelson Mandela, édition de 2018](20-mandela/README.md) | Édition et extrait autorisé repérés | Présentation éditoriale et extrait audio d’une lettre de 1971 identifié. |

## Réassemblage et vérification

Les [segments de PHerc. 172](02-pherc-172/segments.md) et les [données du plancton](09-plancton/README.md) ont leurs instructions et leurs empreintes d’origine. Exécuter `sha256sum -c SHA256SUMS` depuis ce dossier pour contrôler chaque fichier déjà versé.

Les sources ont été recherchées auprès des dépositaires, des éditeurs, des autorités publiques et dans les archives du Web. Des relais ont été repérés pour les pages de Grothendieck, de Turing et de Shell. Le rapport déclassifié d’Able Archer est également disponible dans une [capture d’octobre 2026](https://web.archive.org/web/20261015073229/https://www.archives.gov/files/declassification/iscap/pdf/2013-015-doc1.pdf).
