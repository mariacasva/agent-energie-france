import duckdb
con = duckdb.connect("energie.duckdb")

# Création de la table eco2mix_raw à partir du fichier CSV
con.execute("""
    CREATE OR REPLACE TABLE eco2mix_raw AS
    SELECT * FROM read_csv('data/raw/eco2mix-regional-cons-def.csv',
                           delim=';', header=true,
                           nullstr=['', '-'],
                           sample_size=-1)
""")

print(con.execute("DESCRIBE eco2mix_raw").df())   # liste des colonnes et de leurs types

# Création de la table eco2mix avec les colonnes pertinentes et les types appropriés
con.execute("""
    CREATE OR REPLACE TABLE eco2mix AS
    SELECT DISTINCT
        "Région"                                    AS region,
        CAST("Date - Heure" AS TIMESTAMPTZ)          AS date_heure,
        "Consommation (MW)"                         AS consommation_mw,
        COALESCE("Nucléaire (MW)", 0)               AS nucleaire_mw,
        COALESCE(TRY_CAST("Eolien (MW)" AS DOUBLE), 0)                 AS eolien_mw,
        COALESCE("Solaire (MW)", 0)                 AS solaire_mw,
        COALESCE("Hydraulique (MW)", 0)             AS hydraulique_mw,
        COALESCE("Thermique (MW)", 0)               AS thermique_mw,
        COALESCE("Bioénergies (MW)", 0)             AS bioenergies_mw,
        "TCO Eolien (%)"                            AS tco_eolien_pct,
        "TCH Eolien (%)"                            AS tch_eolien_pct,
        "TCO Solaire (%)"                           AS tco_solaire_pct,
        "TCH Solaire (%)"                           AS tch_solaire_pct,
        "TCO Hydraulique (%)"                       AS tco_hydraulique_pct,
        "TCH Hydraulique (%)"                       AS tch_hydraulique_pct,
        "TCO Bioénergies (%)"                       AS tco_bioenergies_pct,
        "TCH Bioénergies (%)"                       AS tch_bioenergies_pct,
        "TCO Thermique (%)"                         AS tco_thermique_pct,
        "TCH Thermique (%)"                         AS tch_thermique_pct,
        "TCO Nucléaire (%)"                          AS tco_nucleaire_pct,
        "TCH Nucléaire (%)"                          AS tch_nucleaire_pct
    FROM eco2mix_raw
    WHERE "Consommation (MW)" IS NOT NULL AND year(CAST("Date - Heure" AS TIMESTAMPTZ)) BETWEEN 2024 AND 2025
    QUALIFY ROW_NUMBER() OVER (PARTITION BY "Région", CAST("Date - Heure" AS TIMESTAMPTZ)
                           ORDER BY "Heure" DESC) = 1;
""")



# Création de la vue prod_mensuelle_region pour les analyses mensuelles par région
con.execute("""
    CREATE OR REPLACE VIEW prod_mensuelle_region AS
    SELECT
        region,
        year(date_heure)                         AS annee,
        month(date_heure)                        AS mois,
        SUM(consommation_mw * 0.5) / 1000        AS consommation_gwh,
        SUM(nucleaire_mw   * 0.5) / 1000         AS nucleaire_gwh,
        SUM(eolien_mw      * 0.5) / 1000         AS eolien_gwh,
        SUM(solaire_mw     * 0.5) / 1000         AS solaire_gwh,
        SUM(hydraulique_mw * 0.5) / 1000         AS hydraulique_gwh,
        AVG(tco_eolien_pct)                      AS tco_eolien_moyen_pct,
        AVG(tch_eolien_pct)                      AS tch_eolien_moyen_pct
    FROM eco2mix
    GROUP BY region, annee, mois;
""")

# Création de la vue prod_annuelle_region pour les analyses annuelles par région
con.execute("""
CREATE OR REPLACE VIEW prod_annuelle_region AS
SELECT
    region,
    year(date_heure)                         AS annee,
    SUM(consommation_mw * 0.5) / 1000        AS consommation_gwh,
    SUM(nucleaire_mw   * 0.5) / 1000         AS nucleaire_gwh,
    SUM(eolien_mw      * 0.5) / 1000         AS eolien_gwh,
    SUM(solaire_mw     * 0.5) / 1000         AS solaire_gwh,
    SUM(hydraulique_mw * 0.5) / 1000         AS hydraulique_gwh,
    AVG(tco_eolien_pct)                      AS tco_eolien_moyen_pct,
    AVG(tch_eolien_pct)                      AS tch_eolien_moyen_pct
FROM eco2mix
GROUP BY region, annee;
""")

con.close()