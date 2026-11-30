# prod_mensuelle_region — une ligne par région et par mois

| colonne | type | unité | description |
| :--- | :--- | :--- | :--- |
| `region` | texte | — | 12 régions métropolitaines, ex. `'Grand Est'`, `'Île-de-France'` |
| `annee` | entier | — | 2024 ou 2025 |
| `mois` | entier | — | Chiffre de 1 à 12 |
| `consommation_gwh` | réel | GWh | Énergie totale consommée dans le mois |
| `nucleaire_gwh` | réel | GWh | Énergie nucléaire produite dans le mois |
| `eolien_gwh` | réel | GWh | Énergie éolienne produite dans le mois |
| `solaire_gwh` | réel | GWh | Énergie solaire produite dans le mois |
| `hydraulique_gwh` | réel | GWh | Énergie hydraulique produite dans le mois |
| `tco_eolien_moyen_pct` | réel | % | Taux de couverture moyen de la consommation par l'éolien |
| `tch_eolien_moyen_pct` | réel | % | Taux de charge (facteur de charge) moyen de l'éolien |

---

# prod_annuelle_region — une ligne par région et par année

| colonne | type | unité | description |
| :--- | :--- | :--- | :--- |
| `region` | texte | — | 12 régions métropolitaines, ex. `'Grand Est'`, `'Île-de-France'` |
| `annee` | entier | — | 2024 ou 2025 |
| `consommation_gwh` | réel | GWh | Énergie totale consommée sur l'année |
| `nucleaire_gwh` | réel | GWh | Énergie nucléaire produite sur l'année |
| `eolien_gwh` | réel | GWh | Énergie éolienne produite sur l'année |
| `solaire_gwh` | réel | GWh | Énergie solaire produite sur l'année |
| `hydraulique_gwh` | réel | GWh | Énergie hydraulique produite sur l'année |
| `tco_eolien_moyen_pct` | réel | % | Taux de couverture moyen de la consommation par l'éolien sur l'année |
| `tch_eolien_moyen_pct` | réel | % | Taux de charge (facteur de charge) moyen de l'éolien sur l'année |