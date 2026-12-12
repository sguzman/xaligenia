# G03 — Demographic reconstruction: bounded baseline

2026-12-12. First quantitative research tranche; not a national reconstruction of all ancestral groups. Three deliberately separate observation series and a rounded-share series in data.json; 14 count rows in demography.csv. No raw third-party files, full tables, scans or copyrighted prose imported. Record selected facts, derived calculations and citations only. Source catalog expanded from 32 to 38; rights ledger expanded for all six new sources, no item-specific clearance granted.

## 1. Documented Spanish migration observations
Four post-1519 intervals in Hidalgo p.56, table 1.2 (S-000033), checked against page image: 1520–1539: 4022; 1540–1559: 2057; 1560–1579: 7218; 1580–1600: 2360. Their arithmetic subtotal is 15657. A separate 743 baseline is labeled already in Mexico and is excluded from new-period subtotal. The source's inclusive Mexico total is 16,400. Mexico is the source's geographic category, not modern national territory. Yucatán and northern frontier sometimes lack separate figures, not zero. Do not add subtotals to New Spain totals or assign to Jalisco. The original HAHR article warns about sample coverage across periods (S-000038, indexed passage only); no relative flow-rate conclusions from sample sizes.

For 1520–1539, S-000034 reports Andalusia 35%, Old Castile 17.3%, Extremadura 14.8% among 4,022 documented settlers; residual 32.9% calculated from rounded percentages. No integer counts inferred. The source's adjacent Mexico City sentence mixes apparently inconsistent counts and percentages; excluded pending original verification. The earlier conversation's proposed 1540–1559 regional breakdown is NOT verified here; do not promote it to the dataset. Recover original Boyd-Bowman regional tables, disaggregate destinations and assess women/children, class and migration cohorts in A dossiers. S-000037 independently recovers the failed S-000006 DOI via publisher abstract; it is a separate 1976 publication from S-000038.

## 2. Jalisco historical census baseline
Selected Jalisco and national aggregates from S-000035, table 12, 1895–1950. PDF screenshot failed; parsed text and indexed Jalisco row agree but not independent verification. Footer metadata appears inconsistent with 1950 values; treat as provisional until original edition and contemporaneous census series checked. Early census definitions and geographical boundaries require review. 1910–1921 Jalisco reported change: -1.398% (arithmetic only, no causal attribution). Counts are stock, not flows; no ancestry inferred.

## 3. Selection demonstration
S-000036 table 5 reports a restricted Mexico sample of 2,196 migrant observations for birth decades 1540–90, with Andalusia 1,909, Old Castile 199 and León 88. This demonstrates why sampling frames matter; the proportions are not the historical population's origin shares and must not be pooled with the Boyd-Bowman counts. No conclusions about inherent ability, group character or numeracy generalized.

## 4. Missing populations and next steps
- Indigenous communities: use local tributary, household, mission and census records with changing categories and denominators; no estimates from Spanish migrant records. Route G05/G06 and R/A dossiers.
- African forced migration: S-000027 field rights and current release not cleared; distinguish embarked/disembarked, recorded/inferred and descendants. No numbers invented. Route A12.
- Asian-Pacific migration: A13; no defensible baseline yet.
- Colonial Jalisco: S-000024 full text and record locators pending, S-000020 passenger list uninspected, FamilySearch blocked by project-use policy. Local archives and independent primary sources remain alternatives.
- Geographic mapping and boundary reconciliation: G04. No ancestry or cultural transmission percentages inferred from migration or census counts.

G03 completion boundary: initial reproducible migration and population datasets with time slices, sample limitations and explicit unknowns. Expanded geographic/population reconstruction belongs to existing regional and ancestral campaigns; no new campaign added. Census and source-level verification caveats retained before publication. See data.json, demography.csv, derived.json, verify.mjs. Recompute with Node.js (no package dependencies) if available; the identical arithmetic and assertions were performed during this commit preparation, but standalone script execution is unverified.
