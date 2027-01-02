# Journal des versements

## Constitution du fonds · 30 novembre 2026

Chaque versement réunit une unité documentaire, son entrée dans l’inventaire et la provenance de chacun de ses fichiers. L’empreinte SHA-256 porte sur les octets conservés. Le registre initial rassemble les fonds connexes et les vérifications à mener.

L’[état des dix premières unités](https://github.com/danielfebrero/bibliotheque-imperiale/tree/d86de2e484b0e828657f5b8677171f90a1c882c8) documente la première collecte. Le bilan initial figure dans la [version historique du relevé](https://github.com/danielfebrero/bibliotheque-imperiale/blob/3cd43a536c6d12579939938fc150c15543918097/Nomenclature-T01.md).

### Inventaire initial

Les quatre derniers versements sont H01 (Apollo 11), H02 (propositions du World Wide Web), I01 (CO₂ du Mauna Loa) et G02 (rapport médical Apollo-Soyouz). Chaque versement a son propre commit et met à jour l’inventaire et le manifeste.

Le fonds compte 20 unités. L’original NASA est conservé dans un ZIP accompagné d’un PDF de lecture. Le [registre des observations](catalogue/observations.csv) recense 24 pistes avec leur source et leur critère de validation.

## Supplément J01 · Cabinet marquant · 30 novembre 2026

Versement d’un ensemble de douze pièces historiques, chacune ajoutée à `main` dans son propre commit. Les scans restent inchangés. Quatre PDF ont été découpés en fragments binaires pour suivre la convention déjà employée par P22; le guide du dossier donne l’ordre de concaténation, les tailles et les SHA-256 des originaux réassemblés.

La notice `LIRE-MOI.md` et le fichier `SOURCES.md` sont conservés avec le lot. L’inventaire comporte l’unité J01; le manifeste global décrit chaque fichier de pièce et `SHA256SUMS` contrôle les fichiers stockés et les notices locales.

[Ouvrir le dossier Cabinet marquant](fonds/J01-cabinet-marquant/README.md).

## Droits civiques, herbier, son et médecine spatiale · 30 novembre 2026

- [B03 · Les Soviétiques et Berlin, mémorandum à George Shultz](fonds/B03-berlin-1986/README.md) · Division TEI complète d284, tirée de la révision `07d3b195e27c6ccf52bf142383cc46780fb00764` du volume officiel, avec déclarations d’espaces de noms pour une lecture autonome. Cette analyse américaine éclaire les tensions sur la circulation diplomatique à Berlin et les désaccords de lecture visibles dans les annotations marginales.

- [M01 · Codex de Huexotzinco, huit planches de 1531](fonds/M01-huexotzinco/README.md) · Fac-similé PDF institutionnel de huit pages, conservé octet pour octet. Les planches couvrent la série publiée sous cette cote numérique. Le texte judiciaire espagnol associé est une autre composante du dossier. Les huit feuilles d’amate font entrer dans le dossier d’un procès colonial le propre relevé des tributs de la communauté nahua.

- [M02 · To Secure These Rights, rapport fédéral sur les droits civiques](fonds/M02-civil-rights-1947/README.md) · PDF de 196 vues de l’édition fédérale, conservé en deux fragments binaires. La concaténation restitue le fichier Internet Archive à l’octet près. Le rapport fédéral établit un état des atteintes aux droits civiques et consigne les réformes proposées avant les mesures fédérales de 1948.

- [G03 · Research Opportunities in Space Motion Sickness, rapport de 1983](fonds/G03-mal-espace/README.md) · PDF institutionnel intégral de 63 vues et notice NTRS en JSON, conservés octet pour octet. Le scan institutionnel signale des passages peu lisibles. La synthèse permet de comparer les observations américaines et soviétiques sur l’adaptation vestibulaire au début du vol spatial.

- [K01 · Au clair de la lune, phonautogramme du 9 avril 1860](fonds/K01-scott-martinville/README.md) · Deux fichiers Ogg de diffusion d’origine pour les restitutions de mars 2008 et mai 2009, préservés sans réencodage. Les durées de 11,12 s et 20,78 s documentent deux étapes de la lecture acoustique. La trace de voix sur papier est devenue audible bien après sa capture. Les deux restitutions rendent perceptible la différence de vitesse retenue par les restaurateurs.

[Relevé de provenance](https://github.com/danielfebrero/bibliotheque-imperiale/blob/3cd43a536c6d12579939938fc150c15543918097/Nomenclature-T02.md) · [Observations de recherche](catalogue/observations.csv)

## Waitangi, Oztoticpac et Stomachion · 30 novembre 2026

Huit feuilles de Te Tiriti o Waitangi complètent le témoin A02. Le versement ajoute la carte d’Oztoticpac, le télégramme Secto 10009 sur Berlin et deux détails du *Stomachion*. Les fichiers de diffusion sont conservés avec leur provenance et leurs droits. Les deux grands JPEG de Te Tiriti sont répartis en fragments contrôlés à la reconstitution.

Trois lexiques kusunda rejoignent le fonds de sauvetage numérique. Les listes PDF complètent la notice des huit vidéos de terrain et le repérage des deux jeux audio. [Relevé de provenance](https://github.com/danielfebrero/bibliotheque-imperiale/blob/3cd43a536c6d12579939938fc150c15543918097/Nomenclature-T03.md) · [Lexiques et empreintes](fonds/K02-lexiques-kusunda/README.md).

## Cartes, manuscrits et témoignages · 30 novembre 2026

- [F03 · Codex maya de Dresde](fonds/F03-codex-dresde/README.md). PDF officiel en 78 vues, manifeste IIIF, notice METS et index de la pagination.
- [J02 · Universalis cosmographia · mappemonde de Waldseemüller](fonds/J02-waldseemuller-1507/README.md). Assemblage des douze feuilles, JPEG 2000 de 29 700 × 16 500 px, aperçu et métadonnées IIIF.
- [M05 · Entretien de Fountain Hughes, 11 juin 1949](fonds/M05-fountain-hughes/README.md). Copie de l’entretien de 29 minutes, transcription de l’édition pédagogique et renvoi à la transcription intégrale.

Cinq autres unités et dix fichiers de conservation (32 160 536 octets). Les références A04, B05 et G04 complètent respectivement la brochure haïtienne, le télégramme chiffré et la planche de mortalité. Le numéro inaugural du *Cherokee Phoenix* est conservé en quatre JPEG pleine définition. Deux états du texte EpiDoc de P.Oxy. IV 744 prolongent le dossier des lettres d’Oxyrhynque.

Le contrôle du tableau de Nightingale confirme les 24 lignes du CSV G01. Les reproductions NARA de la feuille Zimmermann et les fichiers EpiDoc sont identifiés par version. [Relevé de provenance](https://github.com/danielfebrero/bibliotheque-imperiale/blob/3cd43a536c6d12579939938fc150c15543918097/Nomenclature-T04.md) · [Observations de recherche](catalogue/observations.csv)

[Relevé de provenance](https://github.com/danielfebrero/bibliotheque-imperiale/blob/3cd43a536c6d12579939938fc150c15543918097/Nomenclature-T04.md).

## Presse cherokee, papyrus et tables astronomiques · 30 novembre 2026

- [M06 · Cherokee Phoenix · deuxième numéro](fonds/M06-cherokee-phoenix-1828-02-28/README.md). Les quatre pages en JPEG IIIF à pleine définition, octet pour octet.

- [M07 · Cherokee Phoenix · troisième numéro](fonds/M07-cherokee-phoenix-1828-03-06/README.md). Le PDF institutionnel complet de quatre pages, conservé octet pour octet.

- [D05 · The Oxyrhynchus Papyri · édition originale du volume IV](fonds/D05-oxyrhynchus-papyri-IV-1904/README.md). Le PDF intégral de 346 vues en deux fragments binaires. Le réassemblage restitue le fichier Internet Archive à l’octet près.

- [F04 · Codex maya de Dresde · tables de Vénus](fonds/F04-dresde-tables-de-venus/README.md). Six JPEG originaux de haute définition et un index qui relie les 78 vues du PDF à leurs JPEG source.

## Libertés, responsabilité et coopération internationale · 30 novembre 2026

- [L01 · Kant · Principes métaphysiques du droit et Projet de paix perpétuelle](fonds/L01-kant-droit-et-paix/kant-principes-et-paix-1837.pdf). Fac-similé de l’exemplaire remis, 491 vues, conservé octet pour octet.

- [L02 · Charte des Nations Unies et Statut de la Cour internationale de Justice](fonds/L02-charte-nations-unies/charte-nations-unies.pdf). Copie certifiée conforme de 54 vues, identique au PDF remis et au fichier du dépositaire.

- [L03 · Déclaration universelle des droits de l’homme](fonds/L03-declaration-universelle/declaration-universelle-1948-fr.pdf). Exemplaire français remis, 8 pages, conservé octet pour octet.

- [L04 · Principes de Nuremberg · rapport de la Commission du droit international](fonds/L04-principes-nuremberg/rapport-a-1316-1950-principes-nuremberg-fr.pdf). Rapport officiel français complet, 30 vues, conservé tel que téléchargé.

- [L05 · Traité sur l’espace extra-atmosphérique](fonds/L05-traite-espace/traite-espace-1967-unts-610.pdf). Le fichier du Recueil en 64 vues, identique à l’exemplaire remis.

- [L06 · Résolution 2625 (XXV) · relations amicales et coopération entre les États](fonds/L06-relations-amicales/resolution-ag-2625-1970-records.pdf). Extrait anglais de quatre pages des Documents officiels, conservé octet pour octet.

## Herculanum et Tchernobyl · 30 novembre 2026

- [D06 · Herculanum · le texte conservé du papyrus PHerc. 1667](fonds/D06-herculanum-pherc-1667/README.md). Panorama officiel de 12 000 × 924 pixels, copié à l’octet près. La notice délimite la portion du rouleau qui a survécu et renvoie à la transcription révisée.

- [C05 · Tchernobyl · le message d’assistance de Reagan à Gorbatchev](fonds/C05-tchernobyl-offre-assistance/README.md). Le télégramme anciennement classé secret distingue le message présidentiel et la demande de renseignements sur les retombées.

- [C06 · Tchernobyl · le compte rendu de Hans Blix à son retour de mission](fonds/C06-tchernobyl-retour-blix/README.md). Le document distingue l’appel du 9 mai de sa transmission le lendemain. La notice repère les renvois vers la conférence de presse et les relevés annoncés.

- [C07 · Tchernobyl · la note d’Abramowitz sur les premières estimations de victimes](fonds/C07-tchernobyl-estimation-inr/README.md). Copie FOIA de trois pages avec la feuille de provenance du dépositaire. Les chiffres mentionnés sont des estimations contemporaines.

- [C08 · Tchernobyl · le rapport d’urgence soviétique du 26 avril 1986](fonds/C08-tchernobyl-rapport-urgent-sovietique/README.md). Deux fichiers du même feuillet soviétique, identifiés par la signature, le numéro du document et le guide de la Library of Congress. Cette acquisition documente la piste T06-03.

- [C09 · Tchernobyl · l’allocution de Gorbatchev transmise aux Nations Unies](fonds/C09-tchernobyl-gorbatchev-onu/README.md). A/41/339 est versé dans les six langues officielles. La nomenclature met en regard les dates du rapport soviétique initial, de l’offre américaine, des premières estimations, du retour de mission de l’AIEA et de l’allocution publique.

## Correspondances du XVIIᵉ siècle · 30 novembre 2026

- [B06 · William Perwich à Lord Arlington · la dépêche chiffrée de Paris](fonds/B06-perwich-paris-1670/README.md). Grille de 500 signes, relecture de 414 signes traçables, passages en clair et trois pages de l’édition de 1903. La p. 83 de 1903 omet le passage chiffré. La relecture reproduit l’ordre des colonnes et conserve les lectures incertaines.

- [D07 · Jacques Sennacques à Pierre Le Pers · la lettre restée fermée](fonds/D07-sennacques-1697/README.md). Deux TIFF du pli, note scientifique illustrée et archive complète des 178 textures de surface en six fragments. Une seconde demande d’acte de décès restée dans le coffre postal. Le dépliage numérique a révélé le texte en conservant le pli fermé. Deux lacunes sont signalées.

## Voynich, Vostok, ARPANET et ExComm · 1er décembre 2026

La collecte du 30 novembre ajoute six unités et quatre vues à M07.

- [M07 · Cherokee Phoenix, édition du 6 mars 1828](fonds/M07-cherokee-phoenix-1828-03-06/README.md). Quatre JPEG IIIF pleine définition du lot `batch_gua_cph_ver02` s’ajoutent au PDF déjà conservé. Deux lots de mêmes dimensions coexistent, la version la plus récente est déposée.
- [D08 · Logia d'Oxyrhynque, P.Oxy. I 1](fonds/D08-logia-oxyrhynque/README.md). Édition DCLP en vigueur (TM 62838) et état historique du corpus. Le répertoire `DDB_EpiDoc_XML` du dépôt idp.data est réduit au seul `p.koeln` depuis la migration ; la suite des séries Oxyrhynque est une piste de première priorité.
- [C10 · Première réunion d'ExComm, 16 octobre 1962](fonds/C10-excomm-16-10-1962/README.md). Division TEI complète FRUS d18 du volume XI, transcription des enregistrements du Bureau ovale, copie de lecture comprise.
- [G05 · Nightingale, diagramme de 1859](fonds/G05-nightingale-1859/README.md). Reproduction NLM du second état imprimé. Le fac-similé intégral de l'édition de 1859 (Wellcome fecwftff) reste à réunir.
- [H03 · RFC 1, Host Software](fonds/H03-rfc1/README.md). Fichier de référence de l'RFC Editor, 7 avril 1969.
- [I02 · Vostok, 420 000 ans](fonds/I02-vostok/README.md). Deutérium, CO₂, méthane et notices NOAA, version Petit et al. 1999.
- [F05 · Manuscrit de Voynich](fonds/F05-voynich/README.md). Les 213 vues IIIF pleine définition de la Beinecke, reliure comprise, 560 960 374 octets, et le manifeste IIIF.

[Relevé de provenance](https://github.com/danielfebrero/bibliotheque-imperiale/blob/3cd43a536c6d12579939938fc150c15543918097/Nomenclature-T08.md) · [Observations de recherche](catalogue/observations.csv).

## Classement du 1er décembre 2026

L’[index des cotes](catalogue/cotes.md) donne accès aux 63 unités de l’inventaire principal. L’[index des pistes](catalogue/pistes.csv) regroupe 107 observations des registres antérieurs sous 65 identifiants, avec leur dernier état et les observations d’origine. Le catalogue hors ligne intègre la notice de la planche de Darwin (P22) et renvoie à la notice du cabinet J01 pour ses quatre PDF en fragments.

Les [quatre versements complémentaires](README.md#versements-complémentaires) sont cités avec leur branche et la référence de leur dépositaire. Les correspondances F05 et H03 figurent dans l’[atlas](ATLAS.md) et dans le [relevé de provenance](https://github.com/danielfebrero/bibliotheque-imperiale/blob/3cd43a536c6d12579939938fc150c15543918097/Nomenclature-T08.md). Le [guide de versement](CONTRIBUTING.md) décrit le recalcul des index et des empreintes.

Dans les commits d’origine de quatre versements, C05 désigne la pièce aujourd’hui cotée C10 (ExComm), D05 la pièce D08 (*Logia*), F04 le manuscrit F05 (Voynich) et M06 le numéro de presse M07. Les références du dépositaire permettent de vérifier chaque correspondance. [Relevé des cotes d’origine](https://github.com/danielfebrero/bibliotheque-imperiale/blob/3cd43a536c6d12579939938fc150c15543918097/Nomenclature-T08.md)

## Classement par sujet · 1er décembre 2026

Les [collections](catalogue/README.md) réunissent les notices par sujet. Les cotes identifient les pièces et les identifiants OBS relient chaque piste à ses observations dans le [registre commun](catalogue/observations.csv). Les documents de conservation gardent leurs références et leurs empreintes. [État des instruments avant reclassement](https://github.com/danielfebrero/bibliotheque-imperiale/tree/3cd43a536c6d12579939938fc150c15543918097)

## Rangement des pièces et des pistes · 1er décembre 2026

P22 porte le nom de l’herbier de Darwin. L01 à L06 ont chacun leur dossier dans [Droits, traités et sociétés](catalogue/collections/droits-traites-et-societes.md).

Cinq cotes décrivent des copies déjà conservées au 30 novembre 2026. Leurs 30 fichiers de conservation gardent leurs SHA-256. Les vingt fiches de recherche rejoignent le [registre commun](catalogue/observations.csv) et sont accessibles [par sujet](catalogue/recherches/README.md).

- [C11 · The Soviet “War Scare” · rapport sur Able Archer 83](fonds/C11-able-archer/README.md) · PDF officiel de 109 vues, caviardages conservés.
- [D09 · Papyrus d’Herculanum PHerc. 172 · images de détection d’encre](fonds/D09-herculanum-pherc-172/README.md) · Deux rendus JPEG et 53 images de segments dans un ZIP conservé en six fragments.
- [I03 · Continuous Plankton Recorder · trois jeux de données sur le plancton](fonds/I03-plancton-cpr/README.md) · Deux ZIP Darwin Core en fragments, le CSV d’abondance BCO-DMO v6 sous gzip et sa table de taxons.
- [K02 · Trois lexiques kusunda du Népal](fonds/K02-lexiques-kusunda/README.md) · Trois PDF de 10, 10 et 21 pages conservés à l’octet près.
- [M08 · Canada c. Fontaine · arrêt sur les dossiers des pensionnats](fonds/M08-arret-fontaine/README.md) · PDF bilingue publié par la Cour, 45 pages.

[Arborescence antérieure](https://github.com/danielfebrero/bibliotheque-imperiale/tree/154cdf388978c314df3882e8b6aeb16196e6fc02/fonds) · [Empreintes du versement](https://github.com/danielfebrero/bibliotheque-imperiale/blob/154cdf388978c314df3882e8b6aeb16196e6fc02/fonds/sauvetage-numerique-2026-11-30/SHA256SUMS)

## Contrôle des copies locales · 1er décembre 2026

La photographie IIIF de [Lugano, D10](fonds/D10-lugano-empreintes/README.md), et son manifeste rejoignent le fonds. Les quatre empreintes occupent une même vue. Le texte reste à identifier. Les 69 cotes de `main` ont chacune un contenu documentaire disponible hors ligne dans la version décrite. Les 16 objets fractionnés ont retrouvé l’empreinte de l’original. Les trois PDF de la branche complémentaire ont aussi été réassemblés et la vue WDL 466 contrôlée.

Le versement privé réunit les deux JPEG d’étude de [B06](fonds/B06-perwich-paris-1670/README.md), les trois lexiques [K02](fonds/K02-lexiques-kusunda/README.md) et les deux archives audio liées en S08. La piste P27 garde les seules métadonnées des huit vidéos. [État des copies par cote](catalogue/copies-locales.csv) · [Contrôle des originaux fractionnés](catalogue/reassemblages.csv)

## Heqanakht, les observations solaires de 1859 et le cadastre des clarisses · 1er décembre 2026

- [D11 · Lettre I d’Heqanakht](fonds/D11-heqanakht-lettre-i/README.md). Quatre vues du Met et la notice de l’objet 545445. La demande d’un état écrit des créances à Perhaa ouvre la piste P47.
- [I04 · Carrington](fonds/I04-carrington-soleil-1859/README.md) et [I05 · Hodgson](fonds/I05-hodgson-soleil-1859/README.md). Les deux articles ont été lus et les fac-similés sont conservés en privé. Le croquis diffusé par l’USGS rejoint I04. Le diagramme de Hodgson reste recherché sous P46.
- [I06 · Kew et Greenwich](fonds/I06-kew-greenwich-1859/README.md). Les six fichiers de l’accession 182995 ont été contrôlés. Les en-têtes et les mesures de 11 h 20 du 1er septembre ont été lus pour les deux stations.
- [J03 · Les clarisses d’Annecy](fonds/J03-mercier-clarisses-annecy/README.md). Le volume de la Médiathèque Valais conserve le tableau parcellaire publié en 1881, dont le pré nº 2902 aux Barattes. La copie a été vérifiée contre l’empreinte du dépositaire et conservée en privé. Les [six cartes de 1788](catalogue/recherches/clarisses-annecy.md) restent recherchées sous P45.

Le registre compte trois observations supplémentaires, OBS-0130 à OBS-0132, et l’inventaire principal passe de 69 à 74 cotes. La vérification précédente avait déjà enregistré le fac-similé de Lugano (D10), les copies d’étude de Perwich (B06) et les lexiques et archives audio kusunda (K02 et S08). [État précédant les cinq entrées](https://github.com/danielfebrero/bibliotheque-imperiale/commit/f1e65b48e6cbe09917ae000a91a70fcca3112453) · [État des copies](catalogue/copies-locales.csv) · [Registre des observations](catalogue/observations.csv)

## Classement des copies personnelles chiffrées · 1er décembre 2026

Les copies des deux vues de Perwich (B06), des articles de Carrington et Hodgson (I04 et I05), du volume de Mercier (J03), des trois lexiques (K02) et des deux séries audio kusunda (piste S08) ont été classées dans la [Collection personnelle chiffrée](ATLAS.md#collection-personnelle-chiffrée). L’étendue de chaque exemplaire figure dans l’inventaire et les notices.

## Sauvegarde des archives personnelles chiffrées · 1er décembre 2026

Les huit ZIP de B06, I04–I05, J03, K02 et de la piste sonore S08 sont conservés sur `main`. Le [manifeste de restauration](collection-personnelle-chiffree/manifeste.csv) donne l’empreinte du ZIP privé de référence et celle de chacun des fichiers publiés. Le [mode de restitution](collection-personnelle-chiffree/README.md) permet de retrouver les huit archives.

## Premier versement des contributions personnelles · 1er décembre 2026

Dani a versé sept fichiers dans la collection [Contributions personnelles](catalogue/collections/contributions-personnelles.md). Les cotes N01 à N05 réunissent Globe Tree (deux PDF et un calculateur), *Quatre faces, ou rien*, *La marge de correction* (archive complète), *La Marée d’encre* et *La Rosace de réciprocité*. Les notices consignent les crédits portés par les pièces, les fichiers annexes éventuellement absents et les vérifications effectuées. Le [manifeste](manifest-fichiers.csv) identifie les sept fichiers d’origine par leur nom au versement, leur taille et leur SHA-256.

## Douze sources à accès encadré · 1er décembre 2026

Le [versement complémentaire](https://github.com/danielfebrero/bibliotheque-imperiale/tree/2d96d20f24ba9f1649785828899f75ac7d5da168/fonds/J04-douze-sources-a-acces-encadre) conserve onze nouveaux fichiers documentaires. Le douzième renvoi conduit à la reproduction bilingue déjà conservée sous M08. Parmi les entrées figurent le manuscrit WDL 9672, le rapport public S. Rept. 113-288 et les décisions publiques relatives à Katyń et au procès Barbie. Les autres entrées conservent les chiffres, les métadonnées ou les références qui permettent de retrouver les témoins identifiés. Le [tableau d’intégrité](https://github.com/danielfebrero/bibliotheque-imperiale/blob/2d96d20f24ba9f1649785828899f75ac7d5da168/fonds/J04-douze-sources-a-acces-encadre/integrite.csv) précise le contenu et l’empreinte de chaque copie du dépôt.


## Versement J04 · 1er décembre 2026

Le [lot J04](fonds/J04-douze-sources-a-acces-encadre/README.md) rejoint le fonds principal. Le SHA-256 du fac-similé WDL 9672 a été vérifié sur deux exemplaires. Douze documents complètent les pièces et relevés de la première collecte, dont le fac-similé officiel de 712 pages du Sénat des États-Unis et l’arrêté de classement du parc de la Cité radieuse. Les deux dessins FLC 25367 et FLC 26294 sont documentés et conservés dans l’exemplaire personnel chiffré. Trois PDF sont reconstituables dans leur état d’origine à partir des fragments et des [empreintes de contrôle](catalogue/reassemblages.csv).

La [sauvegarde chiffrée J04](collection-personnelle-chiffree/J04/) comprend dix fragments. Le [manifeste](collection-personnelle-chiffree/manifeste.csv) donne leurs empreintes et le SHA-256 du ZIP privé de 104 501 624 octets. Les 39 fichiers du bordereau public J04, dont le jugement réemployé en M08, et les trois PDF réassemblés concordent avec les empreintes du versement.

## Béliers hydrauliques · 1er décembre 2026

[H04 · Béliers hydrauliques, de Montgolfier aux Ayères de Passy](fonds/H04-beliers-hydrauliques/README.md) conserve la planche II de Montgolfier, son mémoire de 1803, trois essais publiés en 1805 et le catalogue d’Ernest Bollée fils. Les sources locales documentent les installations de Passy et de Reignier-Ésery. P50 suit le plan et les mesures de Passy. P51 suit le catalogue Deloule signalé par la librairie Alain Brieux.

## Trompe hydraulique de Rancié · 1er décembre 2026

[H05 · Trompe hydraulique de la galerie Becquey](fonds/H05-trompe-rancie/README.md) réunit trois PDF extraits des *Annales des mines* de 1828. La planche VII et la description du tome III sont rapprochées du mémoire complet des essais du tome IV. Les 27 vues ont été contrôlées contre les scans sources. La piste P52 et le manifeste donnent les références et les empreintes des copies.

## Cinq versements du 1er décembre 2026

| Cote | Pièces examinées et conservées |
| --- | --- |
| [D12 · Papyrus PHerc. Paris. 4, un passage dans deux scans](fonds/D12-herculanum-pherc-paris-4/README.md) | Deux vues du même passage comparent le scan de 2023 et l’acquisition à 2,4 µm de Grenoble. |
| [H06 · Al-Jazarī, l’horloge à l’éléphant et le lave-mains en forme de paon](fonds/H06-automates-al-jazari/README.md) | L’éléphant du Met et les deux faces du feuillet au paon de Cleveland permettent de rapprocher deux machines du traité. |
| [I07 · La catastrophe de Saint-Gervais et le plan du glacier de Tête-Rousse](fonds/I07-tete-rousse-1892/README.md) | Le plan levé le 19 juillet accompagne le mémoire complet et 18 vues photographiques. La notice BnF passe de F. 7 à F. 9. |
| [B07 · Marie-Antoinette à Fersen, la lettre caviardée du 4 janvier 1792](fonds/B07-marie-antoinette-fersen/README.md) | La lettre et les cartes élémentaires se consultent en clair. Le montage complet des cinq lignes est aussi conservé dans la collection personnelle chiffrée. |
| [I08 · La descente de Huygens sur Titan en trois photographies](fonds/I08-huygens-titan/README.md) | Trois photographies DISR suivent la descente de 16,2 km jusqu’au sol. Un triptyque les réunit sur une page. |

Les observations OBS-0167 à OBS-0171 consignent les vérifications, notamment la lacune de numérotation de l’album de Saint-Gervais. Les 29 fichiers de source, l’extrait du plan et le triptyque figurent au [manifeste](manifest-fichiers.csv). Le montage complet du CRC a sa [sauvegarde chiffrée](collection-personnelle-chiffree/B07/Fersen.zip).

## Intégration de H07 et vérification de B07 · 17 décembre 2026

Les quatre fichiers de [H07](fonds/H07-wright-kitty-hawk/README.md) concordent avec les tailles, les identifiants Git et les SHA-256 du bordereau. Les trois témoins rejoignent les index du fonds principal. Le registre général reprend P58 et OBS-0172, et précise le contrôle demandé pour le feuillet 8 sous P55. Le ZIP chiffré [B07](collection-personnelle-chiffree/B07/Fersen.zip) restitué depuis `main` est identique à l’exemplaire privé. Le contrôle porte sur les octets publiés et sur l’intégrité du conteneur ZIP.

## M09 · De la gare au premier logement · 1er janvier 2027

Le [dossier de Wałbrzych](fonds/M09-walbrzych-1946/README.md) réunit cinq fascicules d’août 1946. Les cinq articles ont été lus sur les images et les cinq PDF conservés tels que diffusés. *Gazeta Ludowa* annonce dès le 12 août les 157 familles, deux jours avant *Trybuna Dolnośląska*. La mention PAP du 13 aide à comprendre pourquoi plusieurs textes se ressemblent. La cinquième vue de *Wolność* remplace une indication de page incertaine.

Les [observations OBS-0174 à OBS-0177](catalogue/observations.csv) ouvrent P59. La commission du logement de Gorce est la première piste à examiner pour confronter le calendrier d’accueil annoncé aux décisions locales. Les procès-verbaux restent à lire.

## M10 · Le poste de Manzanar · 1er janvier 2027

L’[index photographique HABS CA-2399-B](fonds/M10-manzanar/ca2083cap.pdf), une page lue et conservée, distingue huit vues prises par Brian Grogan à l’été 1994. Les deux planches mesurées et les tirages restent à examiner en fichiers originaux. [Notice M10](fonds/M10-manzanar/README.md) · [P24, OBS-0178](catalogue/observations.csv).

## D13 · Fragments du dossier d’Heqanakht · 1er janvier 2027

Trois JPEG du Met et la notice de l’API conservent les six fragments 22.3.523a–f. Les images ont été examinées. La rédaction et la survie de l’état des créances demandé au verso de la lettre I restent incertaines. [Notice D13](fonds/D13-heqanakht-fragments/README.md) · [P47, OBS-0179](catalogue/observations.csv).

## E01 · La date de Laguna · 1er janvier 2027

La date 822 Śaka (900 apr. J.-C.) est retenue pour le catalogue. La ligne 1 des deux états DHARMA, Postma et le National Museum convergent. Le titre 820 Śaka est documenté. Le XML IDENK N. 457 et une photographie originale rejoignent la copie de l’ancien XML. La photographie a été examinée et la lecture indépendante des chiffres gravés reste ouverte. [Notice E01](fonds/E01-laguna/README.md) · [P12, OBS-0180](catalogue/observations.csv).

## I01 · Changement de station de CO₂ · 1er janvier 2027

Cinq fichiers NOAA conservés en plus de l’export mensuel de novembre. Comparaison des dates et des moyennes journalières de juillet 2023. Sur les 21 valeurs publiées par Trends, quatre correspondent à MKO et dix-sept à MLO. [Notice et copies](fonds/I01-mauna-loa/README.md) · [P18, OBS-0181](catalogue/observations.csv).

## P39 · Repères dans les dossiers du procès Mabo · 1er janvier 2027

Les volumes 1, 9 et 13 de la série 1 de MS 9518 et une séquence du fonds GRAHAM_T001 ont été identifiés sur inventaire. Les versions de l’acte de 1982 et les conditions d’accès aux pièces restent à vérifier auprès des dépositaires. [Fiche P39, OBS-0182](catalogue/recherches/mabo.md).

## M10 · Les deux planches mesurées de Manzanar · 1er janvier 2027

Les deux TIFF originaux de HABS CA-2399-B ont été conservés. Les cartouches donnent Zoltan Sugar et le projet de 1994. Le plan et les élévations, puis les coupes et l’ossature, ont été examinés. L’index photographique déjà versé est complété par les planches. Les huit photographies restent à examiner. [Notice M10](fonds/M10-manzanar/README.md) · [P24, OBS-0183](catalogue/observations.csv).

## D02 et D04 · Les lettres de Théon et d’Hilarion · 1er janvier 2027

Les deux vues Digital Bodleian de Théon ont été conservées. Elles montrent la salutation au recto et les traces de l’adresse au verso. Le frontispice de Milligan (1910) a été extrait et comparé à la vue source. Il montre le recto de la lettre d’Hilarion. Le verso reste recherché en image. [D02](fonds/D02-theon/README.md) · [D04](fonds/D04-hilarion-alis/README.md) · [P10 et S14, OBS-0184 et OBS-0185](catalogue/observations.csv).

## G05 · Les chiffres du diagramme de Nightingale · 1er janvier 2027

Les 96 valeurs de la transcription du tableau II de 1859 concordent avec le CSV déjà collationné en G04. Les 72 taux ont été recalculés. Une erreur d’effectif dans Protovis a été quantifiée pour juillet 1854. Le JSON stdlib est conservé. Le fac-similé complet reste recherché. [Notice et données G05](fonds/G05-nightingale-1859/README.md) · [P15 et S13, OBS-0186 et OBS-0187](catalogue/observations.csv).

## F03 · Deux pages du codex de Dresde sur les éclipses · 1er janvier 2027

Les pages 53 et 54 du codex ont été examinées et copiées dans les JPEG ORIGINAL de la SLUB. L’index relie les pages numérotées aux vues 56 et 57 du PDF. Le motif de D54b a été rapproché de la description épigraphique publiée. [Notice et copies F03](fonds/F03-codex-dresde/README.md) · [P20, OBS-0188](catalogue/observations.csv).

## D03 · Les premiers vers du Shījīng · 1er janvier 2027

Quatre vers de 關雎 alignés entre le témoin Ming, Legge et le JSON simplifié. Deux fac-similés partiels ont été conservés. La date de Legge imprimée à la page de titre (1871) est documentée avec celle de la notice Internet Archive (1893). [Notices et copies D03](fonds/D03-shijing/README.md) · [P11, OBS-0189](catalogue/observations.csv).

## J02 · Les douze vues de la mappemonde de Waldseemüller · 1er janvier 2027

Le PDF pédagogique de la Library of Congress est conservé. Ses douze vues ont été reliées à leurs positions, et AMERICA a été lu sur la vue 3. Le verso de la feuille supérieure gauche documenté au catalogue reste à localiser en image. [Notice et copies J02](fonds/J02-waldseemuller-1507/README.md) · [P19, OBS-0190](catalogue/observations.csv).

## P46 · Registres pour retrouver le dessin de Hodgson · 1er janvier 2027

La Royal Astronomical Society catalogue le volume des séances ordinaires et le registre des soumissions couvrant novembre 1859. Les notices ont été consultées. L’entrée du 11 novembre et l’agrandissement restent à retrouver. [P46, OBS-0191](catalogue/observations.csv) · [Notice I05](fonds/I05-hodgson-soleil-1859/README.md).

## F03 · Les huit pages des tables d’éclipses · 1er janvier 2027

Les six JPEG du groupe ORIGINAL manquants (pages 51, 52 et 55–58) ont été examinés et copiés intégralement. Ils complètent les pages 53 et 54. On voit la séparation rouge des registres, les nombres en points et barres et des motifs figurés. [Notice F03](fonds/F03-codex-dresde/README.md) · [P20, OBS-0192](catalogue/observations.csv).

## P20 · Provenance du PDF Förstemann de 74 vues · 1er janvier 2027

Les PDF FAMSI et Wikimedia concordent octet pour octet. Trois planches publiées par la SLUB servent de comparaison. La page de titre de l’exemplaire imprimé reste recherchée. [Notice F03](fonds/F03-codex-dresde/README.md) · [P20, OBS-0193](catalogue/observations.csv).

## M10 · L’entrée de Manzanar photographiée en 1943 · 1er janvier 2027

Les numérisations du négatif et du tirage d’Ansel Adams sont conservées en TIFF source, avec deux JPEG de consultation. La légende de Grogan en fait un point de comparaison avec le relevé de 1994. [Notice M10](fonds/M10-manzanar/README.md) · [P24, OBS-0194](catalogue/observations.csv).

## P60 · Gorce et le puits Witold · 1er janvier 2027

La page 7 de *Trybuna Tygodnia* du 15 février 1948 a été localisée et consultée. Le fonds Victoria, 84/606/0, et deux notices d’unités ont été vérifiés. [Fiche P60](catalogue/recherches/witold-gorce-1948.md) · [Observation OBS-0195](catalogue/observations.csv).

## H06 · L’horloge à l’éléphant, autre photographie du Met · 1er janvier 2027

DT459 donne un second cadrage de la face illustrée, avec ses bords et son fond de montage. Les cinq images du Met ont été vérifiées. Le verso reste à retrouver. [Notice H06](fonds/H06-automates-al-jazari/README.md) · [P54, OBS-0196](catalogue/observations.csv).

## F02 · Vues de la feuille du Stomachion · 2 janvier 2027

Le composite 177r–172v et le montage de la photographie historique de 172v sont conservés en JPEG réassemblables. Les planches de l’édition situent le début du fragment à la colonne 2 de 177r. [Notice F02](fonds/F02-stomachion/README.md) · [P14, OBS-0197](catalogue/observations.csv).

## P45 · Les tabelles d’Annecy-le-Vieux · 2 janvier 2027

Les cotes 1 Cd 1197–1198 précisent le fonds de comparaison pour la parcelle 2902. La transcription du placet des Bois de 1739 a été lue aux p. 179–180 de l’édition de Sébastien Savoy. Les originaux et le recueil de 1788 restent à consulter ou à localiser. [Fiche de recherche et références](catalogue/recherches/clarisses-annecy.md) · [P45, OBS-0198](catalogue/observations.csv).

## H02 · La bibliothèque commune libwww 2.14 · 2 janvier 2027

L’archive source de novembre 1993 a été déposée à l’identique. Le README et le fichier de version permettent de la distinguer du serveur et du navigateur annoncés dans les premières distributions. [Notice H02](fonds/H02-web/README.md) · [P17, OBS-0199](catalogue/observations.csv).

## I09 · Les courbes de rotation de Vera Rubin · 2 janvier 2027

L’article publié a été conservé en PDF intégral. La galaxie F568-3, visible aux figures 5 et 6, fournit un repère pour le dépouillement de la boîte 199. [Notice I09](fonds/I09-rubin-rotation/README.md) · [P31, OBS-0200](catalogue/observations.csv).

## A05 · La copie manuscrite Longpré de la déclaration d’indépendance d’Haïti · 2 janvier 2027

Les quatre JPEG de diffusion de Duke sont conservés dans l’ordre IIIF. La comparaison de la fin de la copie à la brochure a aussi précisé l’ordre de lecture des clichés A01. [Notice A05](fonds/A05-haiti-longpre/README.md) · [P01 et S10](catalogue/observations.csv).

## H04 · Les premières vues de l’Album n° 8 de Deloule · 2 janvier 2027

Les photographies de la couverture et de trois pages ont été lues. L’index du fonds 130 W identifie un dossier d’entreprise Deloule à Lyon. Le sommaire de l’album, le contenu du dossier et le plan de pose de Passy restent à vérifier. [Notice H04](fonds/H04-beliers-hydrauliques/README.md) · [P50 et P51, OBS-0203 et OBS-0204](catalogue/observations.csv).

## H01 · Les 31 pages du listing de guidage d’Apollo 11 · 2 janvier 2027

L’impression du 14 juillet 1969 porte la révision 001 de LMY99. Les vues des p. 798–828 ont été extraites du fac-similé Virtual AGC et contrôlées par comparaison de rendu avec le PDF source. [Notice H01](fonds/H01-apollo11/README.md) · [P16, OBS-0205](catalogue/observations.csv).

## B02 · Le fac-similé du premier entretien privé de Genève · 2 janvier 2027

Les sept vues du mémorandum américain ont été extraites du dossier Matlock et contrôlées contre les rendus de diffusion. La divergence de chronologie entre les mémoires de Gorbatchev et la trace américaine sur l’Afghanistan est signalée sous P05. [Notice B02](fonds/B02-geneve/README.md) · [OBS-0206](catalogue/observations.csv).

## E02 et E03 · Du texte édité aux pierres de Canggal et de Kalasan · 2 janvier 2027

Une photographie de la face de Canggal D 4 a été conservée dans sa version originale de diffusion. La planche de Bosch et la légende d’OD 7466 précisent les témoins photographiques de Kalasan D 147. [Notices E02](fonds/E02-canggal/README.md) · [E03](fonds/E03-kalasan/README.md) · [P13, OBS-0207](catalogue/observations.csv).

## P09 · Deux témoins apparentés au calcul du nīm de Tombouctou · 2 janvier 2027

Le JPEG de F05 sur la branche complémentaire correspond à la première des 24 vues de WDL 466. Le poème de la vue 2 se retrouve, avec variantes, dans deux notices de manuscrits à El Atteuf et au Caire. Aucun raccord à la dernière vue du manuscrit de Tombouctou n’est encore attesté. [Fiche P09](catalogue/recherches/wdl466-calcul-nim.md) · [OBS-0208](catalogue/observations.csv).

## M11 · Les cours pour les mineurs de Wałbrzych · 2 janvier 2027

La chronique de décembre 1946 atteste des cours de polonais déjà en cours à Biały Kamień. Le journal de juillet 1947 donne les effectifs de quatre lieux. Les deux pages sont conservées. Le témoignage d’août, lu, est cité. La cote des dossiers de la commission reste à trouver. [Notice M11](fonds/M11-cours-mineurs-walbrzych/README.md) · [P61, OBS-0209](catalogue/observations.csv).

La taille et les empreintes de la notice locale D11 (Met 22.3.516) ont été corrigées au manifeste d’après les octets déjà publiés. Cette version comporte le renvoi aux trois vues D13.

## P45 · L’atlas cadastral d’Annecy-le-Vieux repéré à la BnF · 2 janvier 2027

Pierre Broise cite la mappe de 1732 sous le n° 15, p. 874. La BnF localise un atlas cartographique sur la commune, publié en 2003, en version électronique **NUMAV-865839**. La notice a été lue. La vérification de la parcelle nº 2902 et la localisation du recueil des clarisses de 1788 restent ouvertes. [Notice BnF](https://catalogue.bnf.fr/ark:/12148/cb390185213) · [Fiche P45](catalogue/recherches/clarisses-annecy.md) · [OBS-0210](catalogue/observations.csv).

## M12 · La brochure du discours de Frederick Douglass · 2 janvier 2027

Le tirage de Rochester de 1852 est conservé en 46 vues. La lettre imprimée de Susan F. Porter demande cent exemplaires à distribuer. L’exemplaire annoté par Susan B. Anthony est localisé par inventaire à la Library of Congress. Le verso en image reste à examiner. [Notice M12](fonds/M12-douglass-rochester-1852/README.md) · [P62, OBS-0211](catalogue/observations.csv).

## I06 · Les trois planches de Kew de 1861 · 2 janvier 2027

Le mémoire de Balfour Stewart est conservé en 12 vues. Les planches IX à XI montrent la déclinaison, la force horizontale et la force verticale. La citation de Carrington à la p. 428 donne « Holloway », là où l’édition de 1859 donne « Highgate ». [Notice I06](fonds/I06-kew-greenwich-1859/README.md) · [P46, OBS-0212](catalogue/observations.csv).
