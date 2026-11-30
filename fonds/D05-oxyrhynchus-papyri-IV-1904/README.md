# D05 · The Oxyrhynchus Papyri · édition originale du volume IV

**Londres, 1904** · Bernard P. Grenfell et Arthur S. Hunt, *The Oxyrhynchus Papyri*, Part IV, Egypt Exploration Fund. Numérisation de l’exemplaire des University of California Libraries, diffusée par Internet Archive sous l’identifiant oxyrhynchuspapyr04gren.

La lettre d’Hilarion à Alis (P.Oxy. IV 744) occupe les pages imprimées 243–244, soit les vues 259–260 du PDF. L’édition contient une notice, le texte grec, l’adresse au verso, une traduction anglaise et des notes. Elle fournit un témoin imprimé à confronter aux deux fichiers EpiDoc de la [cote D04](../D04-hilarion-alis/README.md).

**Source et droits** · Fac-similé du volume complet, comprenant les feuillets liminaires, le texte suivi, les index et les planches. Domaine public pour l’édition de 1904. [Notice et numérisation Internet Archive](https://archive.org/details/oxyrhynchuspapyr04gren) · [Fiche du fac-similé diffusé sur Wikimedia Commons et statut de l’édition](https://commons.wikimedia.org/wiki/File:The_Oxyrhynchus_papyri_(IA_oxyrhynchuspapyr04gren).pdf) · [Inventaire du papyrus original à Toronto](https://discoverarchives.library.utoronto.ca/downloads/papyri-collection.pdf)

## Réassembler le PDF

Depuis ce dossier, concaténer les deux fragments binaires dans l’ordre et vérifier l’empreinte du résultat.

```sh
cat The-Oxyrhynchus-Papyri-IV-1904.pdf.part-01 The-Oxyrhynchus-Papyri-IV-1904.pdf.part-02 > The-Oxyrhynchus-Papyri-IV-1904.pdf
printf '%s  %s\n' '06e96a191b90fbeb782838fec3b800e8428e5c444d95b305f03e6cd1b71e5953' 'The-Oxyrhynchus-Papyri-IV-1904.pdf' | sha256sum -c -
```

Le PDF reconstitué contient 16 043 321 octets. L’empreinte SHA-1 du PDF de diffusion concorde avec celle publiée par [Internet Archive](https://archive.org/metadata/oxyrhynchuspapyr04gren).


## Fichiers conservés

| Fichier | Format | Octets | SHA-256 |
| --- | --- | ---: | --- |
| [The-Oxyrhynchus-Papyri-IV-1904.pdf.part-01](The-Oxyrhynchus-Papyri-IV-1904.pdf.part-01) | Binaire · fragment 1/2 | 8 388 608 | 2a8b02090c26cb55d689646a6abfbd351c775117421e1416982450575f65856b |
| [The-Oxyrhynchus-Papyri-IV-1904.pdf.part-02](The-Oxyrhynchus-Papyri-IV-1904.pdf.part-02) | Binaire · fragment 2/2 | 7 654 713 | 8790b694e2ca79529a00b8ddad7b05f0c0c0f1a53a598e02fb3bc2e0fb9165ef |
