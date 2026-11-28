# Verification - Nashville Parcels ownership brief, 2026-11-28

## Thesis (story gate 13.1, recorded BEFORE analysis, in reviewer-notes.md)
Most Nashville parcels carry a Davidson County mailing address, but a substantial share of total appraised value is mailed to owners outside the county, and a small set of repeat owners holds a disproportionate share of parcels and value. The analysis supports the thesis: outside-Davidson mailing is 14.10% of parcels and 28.53% of appraised value; 947 recorded names hold 10+ parcels each, 9.98% of all parcels.

## Pre-flight audit
Script: code/audit.py. Output: data/audit_output.txt. Result: AUDIT PASS, run before build_stats, charts, and prose.

- Zero/null sentinel handling: SalePrice null/unparseable 56,293, zero 41,934, positive 189,701 (SalePrice is not used for any brief figure; recorded because it is the roll's other money field). TotlAppr null 3,102, zero 97, positive 284,729: zero/blank appraisal is mapped to unknown value - those 3,199 parcels stay in every parcel count and are excluded from value sums and value denominators. LandAppr mirrors TotlAppr (3,102 null, 100 zero); ImprAppr zero on 33,627 parcels is a recorded zero improvement value on land-only parcels, not treated as missing anywhere because no brief figure uses ImprAppr alone. Acres zero on 70,495 parcels (condominium and zero-lot parcels); no brief figure uses Acres. No "unknown" group is dropped from any share: geography shares use the full 287,928 denominator and the unknown group (60 parcels) is printed.
- Polarity / matched-vs-excluded sample: the TotlAppr > 0 filter includes 284,729 parcels and excludes 3,199; audit prints 3-row samples of each side (excluded sample includes a church and vacant land with recorded sale prices but zero appraisal - consistent with exempt or unappraised parcels being the excluded population, not a polarity error).
- Numerator/denominator unit agreement: every share is parcels over parcels on the stated population, or appraised dollars over appraised dollars over the 284,729 positive-appraisal population. Asserted in audit and build_stats (geography parcel counts sum to 287,928).
- Categorical exhaustiveness: audit records Counters for every column used in a hardcoded filter or grouping - OwnState (74 values incl. blank 61; TN 264,148), OwnCountry (US 287,808, blank 64, CA 31, DE 7, AU 7, GB 4, JP 3, CH 2, NO 1, KY 1 - KY read as a recorded country code as-is), LUDesc (90 values incl. blank 17,241 and the misspelling VACANT RESIENTIAL LAND 1,164, counted in the vacant group and disclosed), Council (42 raw values: zero-padded, unpadded variants, blank 53 - normalized to 35 districts), TaxDist (15), PropCity (18).

## Join hygiene (Section 10.2)
- No external join is performed. The geography classification is internal to the roll: mailing ZIP against the set of ZIPs appearing as PropZip in the same roll (39 ZIPs). Shared-boundary ZIPs classify as Davidson, which can only overstate the Davidson share; disclosed in the brief.
- Physical scale: the roll is the full parcel population of Davidson County - 287,928 parcels and $250,731,671,005 in recorded appraised value - printed alongside every share.
- Built-in internal control group: parcels whose mailing address string equals the property address string (156,139 parcels) classify as Davidson County at 99.98% under the ZIP rule. The method produces the expected near-total local rate on a population that is local by construction.

## Methods checklist (Section 3)
- Base rates and exposure: the roll is the full population, not a sample; shares are population shares. No external exposure denominator exists or is implied.
- Direction of causality: no causal claim is made; the brief describes a mailing-geography distribution only.
- Category and definition changes: single snapshot (2026-11-28 pull); no time window, so no trend or category-change risk. LUDesc and Council recording variants found by the audit Counters are normalized and disclosed.
- Exact date range: snapshot pulled 2026-11-28; the roll is the assessor's current published view.
- Joins: none (see join hygiene). Match-rate item not applicable; the internal classification covers 287,868 of 287,928 parcels (99.98%), with 60 unknown printed.
- Small counts: foreign (56 parcels) and unknown (60 parcels) shares are always printed with their counts. No group under 30 cases is given a standalone percentage claim.
- Official definitions: land-use labels are the roll's own LUDesc values; "appraised value" is the roll's TotlAppr field as recorded by the Assessor of Property.

## Independent verification
Script: code/verify_independent.py (separate csv-only implementation). Output: data/verify_independent_output.json. All 14 checks pass: rows 287,928; per-geography parcel counts and value shares for all five groups; total appraised value; >=10-parcel owner total (28,722); top owner by count (METRO GOV'T WW WATER & SEWER).

## Sync gate (Section 10.3)
- README dependency list matches code imports (requests/pandas for pull; pandas/numpy for audit and build; matplotlib for charts; Pillow for hero composite; standard library only for the verifier).
- Every number in brief-draft.md cross-checked against stats.json after the final build_stats run, including derived shares (40,606 / 287,928 = 14.10%; 71,530,365,175 / 250,731,671,005 = 28.53%; 23,663 / 287,928 = 8.22%; 57,980,150,520 / 250,731,671,005 = 23.12%; 28,722 / 287,928 = 9.98%; 144,233 / 156,760 = 92.01%).

## Story gate (Section 13)
- Thesis: above, recorded before analysis.
- Cold reader: COMPLETED at QA 2026-11-28 (fresh reader, brief-draft.md only). Point returned: "Parcels whose owners get their mail outside Davidson County are a small minority of Nashville parcels but hold a disproportionately large share of the city's appraised value, concentrated in out-of-state and non-single-family parcels." - matches the recorded thesis in substance. Most memorable number: 28.5 percent ($71.5B of $250.7B) - the headline finding. Bored/lost: the Land use section. Story gate PASS (point matches, memorable number is the headline; the bored point is recorded, and the Land use section was completed at QA with the two omitted groups - Industrial/warehouse and Institutional/public - restored from stats.json, no figure changed).
- Human-scale conversion: headline carries one, labeled derived - about $285 of every $1,000 of appraised value sits on parcels mailed outside Davidson County (28.53%), and about $231 of every $1,000 on parcels mailed out of state (23.12%).

## Privacy check
The brief names only aggregate counts and the largest recorded owner name strings, which are predominantly public bodies, institutions, and companies as recorded on a public assessor roll. No individual addresses, contact data, or parcel-level rows for individuals are printed. Two individual-name holders appear in the top-by-count list in stats.json only (a revocable trust at rank 10); the brief's printed top-five by count contains no individual names.
