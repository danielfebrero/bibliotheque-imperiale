# I01 · CO₂ atmosphérique · moyennes mensuelles du Mauna Loa

mars 1958 à octobre 2026, fichier du 19 novembre 2026 · Hawaï · table numérique, notice en anglais.

NOAA Global Monitoring Laboratory et Scripps Institution of Oceanography · GML Trends · co2_mm_mlo.txt.

Export UTF-8 du texte intégral affiché par la NOAA, en-tête inclus, 824 lignes mensuelles. La note du producteur identifie les valeurs interpolées et le recours temporaire à la station du Maunakea après l’éruption de 2022. Cette information est indispensable à la comparaison dans le temps.

## P18 · Changement temporaire de station en 2022–2023

**Témoins localisés.** La NOAA, Global Monitoring Laboratory, publie la série Trends et les fichiers de station de Maunakea (**MKO**) et de Mauna Loa (**MLO**). Le DOI **10.15138/yaf1-bk21** et les noms de fichier repèrent la version du 11 août 2026. La cote interne **I01** désigne ce dossier sur `main`. Les deux exports Trends ajoutés sont datés des 16 et 31 décembre 2026. L’export du 19 novembre, décrit ci-dessus, conserve son propre état. [Notice Trends](https://gml.noaa.gov/ccgg/trends/data.html) · [Notice des stations](https://doi.org/10.15138/yaf1-bk21)

**Ce qui a été lu.** Les en-têtes et les lignes du 27 novembre 2022 au 10 juillet 2023 ont été contrôlés dans les fichiers de stations. Les 21 valeurs de juillet du CSV journalier Trends ont été comparées aux deux stations au centième de ppm. Le journal NOAA date la reprise instrumentale à Mauna Loa du **5 juillet 2023**. Le CSV Trends prend ses quatre premières valeurs de juillet à **MKO**, omet les **5, 6 et 7 juillet**, puis publie sa première moyenne quotidienne de **MLO le 8 juillet**, à **422,15 ppm**. Il contient au total quatre valeurs MKO et dix-sept MLO pour ce mois. Dans le fichier de station MLO, les 5–7 juillet portent `*..` et `nvalue=0`. La reprise des mesures et la première moyenne quotidienne disponible marquent deux événements distincts. [Journal NOAA](https://gml.noaa.gov/ccgg/trends/trends_log.html) · [Documentation des drapeaux et de l’étalonnage](https://gml.noaa.gov/aftp/data/trace_gases/co2/in-situ/surface/README_co2_surface-insitu_ccgg.html)

| Mois | Trends, moyenne publiée | Fichier mensuel de la station MKO |
| --- | ---: | ---: |
| Décembre 2022 | 418,99 ppm · 24 jours | 419,12 ppm · 24 jours |
| Avril 2023 | 423,35 ppm · 28 jours | 423,31 ppm · 27 jours |
| Juillet 2023 | 421,83 ppm · 21 jours | 421,73 ppm · 31 jours |

L’en-tête du CSV mensuel Trends décrit une correction au milieu du mois à partir du cycle saisonnier moyen. Le tableau conserve les valeurs des produits tels que publiés. Les deux produits gardent leurs méthodes et leurs versions propres. Les fichiers des stations documentent l’échelle **CO2_X2019** et l’unité `µmol/mol` d’air sec (ppm). Le CSV mensuel de décembre ajoute novembre 2026. Pour juillet 2023, la moyenne publiée reste à 421,83 ppm dans les deux exports mensuels. La valeur désaisonnalisée passe de 421,46 à 421,47 ppm.

**Copie.** Les cinq nouveaux fichiers ont été téléchargés dans leur format de diffusion et conservés sans transformation. Le fichier NetCDF MLO a été ouvert et ses dates, valeurs et drapeaux ont été comparés au fichier texte de station sur la période contrôlée. Les en-têtes des TXT MKO décrivent la licence CC0 1.0. Crédit des données de station · G. Pétron et al. (2026), NOAA/GML, version du 11 août 2026. Le journal du producteur et l’annonce du 29 novembre 2022 de Scripps ont également été lus. [Licence CC0](https://creativecommons.org/publicdomain/zero/1.0/) · [Annonce Scripps](https://scripps.ucsd.edu/news/historic-keeling-curve-observation-interrupted-volcanic-eruption)

**Documents recherchés.** Pointer les moyennes horaires du 5 au 7 juillet 2023 et les critères de sélection appliqués, puis chercher les journaux instrumentaux et la série indépendante de Scripps. [Registre P18, OBS-0181](../../catalogue/observations.csv)

Crédits et réutilisation — NOAA/GML et Scripps Institution of Oceanography. Citation et conditions d’utilisation conservées en tête de la série.

Notice — <https://gml.noaa.gov/ccgg/trends/data.html>

| Fichier conservé | Nature | Taille en octets | SHA-256 |
|---|---|---:|---|
| [co2_mm_mlo.txt](co2_mm_mlo.txt) | pièce | 59748 | `e6d6c73cd73eab0ccc27123035a0adeab1a34584b91a06a8e6b82ad4a6664ec6` |
| [co2_mm_mlo.csv](co2_mm_mlo.csv) | Trends mensuel · export d’origine du 16 décembre 2026 | 38894 | `6b9fb4b215dfc1b83c5248c37c2b6b2d87728600bbd920aaee7bc67b144a52a6` |
| [co2_daily_mlo.csv](co2_daily_mlo.csv) | Trends journalier · export d’origine du 31 décembre 2026 | 434688 | `deecb50b53c2d99a4b7608727428cc0862fae4c4272d3de3423a45408e563a81` |
| [co2_mko_surface-insitu_1_ccgg_DailyData.txt](co2_mko_surface-insitu_1_ccgg_DailyData.txt) | MKO journalier NOAA · version du 11 août 2026 | 193133 | `dc5ff489780490a69f4f668eb3a224faebf957da322a858a1183fa6f30d09301` |
| [co2_mko_surface-insitu_1_ccgg_MonthlyData.txt](co2_mko_surface-insitu_1_ccgg_MonthlyData.txt) | MKO mensuel NOAA · version du 11 août 2026 | 16456 | `fc02e068932e4c1d42e7854b07cfcbd4b0fc1cf6443acadeb1eabc70a5a86e7e` |
| [co2_mlo_surface-insitu_1_ccgg_DailyData.nc](co2_mlo_surface-insitu_1_ccgg_DailyData.nc) | MLO journalier NOAA · version du 11 août 2026 | 477806 | `809ed519723cd8588c3fdd4c4d91eb7f56ca5a492e6329c4b75aaae009e3db5f` |

[Collection « Climat et histoire naturelle »](../../catalogue/collections/climat-et-histoire-naturelle.md) · [Notice historique](https://github.com/danielfebrero/bibliotheque-imperiale/blob/3cd43a536c6d12579939938fc150c15543918097/Nomenclature-T01.md#L364)
