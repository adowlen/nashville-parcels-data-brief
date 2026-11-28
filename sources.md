# Sources - Nashville Parcels ownership brief, 2026-11-28

Single primary source for every figure: **Parcels view (Parcels_view, ArcGIS FeatureServer layer 0)**, Metropolitan Government of Nashville and Davidson County, https://services2.arcgis.com/HdTo6HJqh92wn4D8/arcgis/rest/services/Parcels_view/FeatureServer/0 - pulled 2026-11-28, server count 287,928, pulled rows 287,928 (data/parcels_raw.csv, data/pull_log.json). All shares are derived from this roll and labeled derived in the brief.

| Figure in brief | Fields | Basis |
|---|---|---|
| 287,928 parcels; $250,731,671,005 total appraised value | TotlAppr | Value summed over 284,729 parcels with TotlAppr > 0; 3,199 zero/blank treated as unknown value |
| Geography shares (parcels and value) and medians | OwnZip, OwnState, OwnCountry vs PropZip set | Method in brief Methods and stats.json geography_method |
| Outside Davidson: 40,606 parcels, $71,530,365,175 | derived | elsewhere-TN + out-of-state + foreign groups |
| Top mailing states (CA 4,994; TX 2,094; FL 2,007; GA 1,671; AZ 1,446) | OwnState | Full-roll counts |
| Single-family subset (156,760 parcels; 92.0% Davidson-mailed) | LUDesc = SINGLE FAMILY | Roll's own label |
| Same-address control (156,139 parcels; 99.98% Davidson) | OwnAddr1 vs PropAddr string equality | Internal control, section 10.2 |
| Owner concentration and top holders | Owner (case/space/period normalized only) | 229,211 distinct normalized names |
| Land-use groups | LUDesc (90 values; Counter in data/audit_output.txt) | Grouping printed in brief; misspelled VACANT RESIENTIAL LAND counted as vacant |
| Council districts (35; District 19 37.2% outside, $41,701,425,528) | Council (zero-pad normalized) | 53 parcels carry no district |

No second dataset is used. No figure is taken from any other publication.
