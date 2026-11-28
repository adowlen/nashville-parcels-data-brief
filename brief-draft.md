# Who owns Nashville: 14.1 percent of parcels, 28.5 percent of appraised value, mail outside Davidson County

**One-line summary:** Of the 287,928 parcels on the Davidson County assessor roll pulled on November 28, 2026, 40,606 parcels (14.1 percent, derived) carry an owner mailing address outside Davidson County, and those parcels hold $71.5 billion of the roll's $250.7 billion in total appraised value (28.5 percent, derived).

Start with the scale. Machine Readable pulled the full Parcels view from Metro's ArcGIS service on November 28, 2026; the pulled row count matches the server's own count exactly (287,928). One row is one parcel. The roll records $250,731,671,005 in total appraised value (TotlAppr) across the 284,729 parcels with a positive recorded appraisal; 3,199 parcels carry a zero or blank appraisal and are counted in every parcel total and excluded from every value figure. Appraised value in this brief is the assessor's recorded appraisal, not a sale price and not a market estimate.

The geography in this brief is mailing geography. Each parcel is classified by the owner's mailing address on the roll (OwnZip, OwnState, OwnCountry): Davidson County means the mailing ZIP is one of the ZIP codes that appear as a property ZIP in this same roll; elsewhere in Tennessee means a Tennessee mailing address outside that ZIP set; out of state means a mailing address in another US state; foreign means a recorded non-US OwnCountry. A mailing address is where the assessor sends mail for a parcel. It is a proxy for owner location, not proof of where an owner lives: owners also mail to registered agents, accountants, PO boxes, and corporate headquarters.

## Parcels and value, by owner mailing geography

- Davidson County: 247,262 parcels (85.9 percent, derived), $179,192,793,630 in appraised value (71.5 percent, derived), median parcel appraisal $417,200.
- Out of state: 23,663 parcels (8.2 percent, derived), $57,980,150,520 (23.1 percent, derived), median parcel appraisal $419,700.
- Elsewhere in Tennessee: 16,887 parcels (5.9 percent, derived), $13,270,499,155 (5.3 percent, derived), median parcel appraisal $326,350.
- Foreign: 56 parcels (0.02 percent, derived), $279,715,500 (0.11 percent, derived). The count is printed with the share because the group is small.
- Unknown (no mailing state or ZIP recorded): 60 parcels (0.02 percent, derived), $8,512,200.

The parcel share and the value share describe different populations. Out-of-state mailing addresses are 8.2 percent of parcels and 23.1 percent of appraised value, a gap of about 15 percentage points (derived). The largest out-of-state mailing states are California (4,994 parcels), Texas (2,094), Florida (2,007), Georgia (1,671), and Arizona (1,446).

Human scale (derived): of every $1,000 of appraised value on the roll, about $285 sits on parcels whose owner mail goes outside Davidson County, and about $231 sits on parcels mailed out of state.

## The single-family subset

Single-family parcels (the roll's own LUDesc label, 156,760 parcels) sit closer to the county than the full roll: 144,233 of them (92.0 percent, derived) carry a Davidson County mailing address, 7,561 (4.8 percent, derived) an out-of-state mailing address, and 4,952 (3.2 percent, derived) an address elsewhere in Tennessee. The outside-county value concentration on the full roll is therefore not a single-family pattern alone; it is carried in larger part by the non-single-family stock printed in the land-use section below.

As an internal control on the mailing method: 156,139 parcels record a mailing address string identical to the property address string, and 99.98 percent of those parcels (derived) classify as Davidson County under the ZIP rule above. A mailing-equals-property population classifies as local at near-total rates, which is the result the method should produce if the ZIP classification is working.

## Repeat owners

The roll records 229,211 distinct owner name strings after normalizing case, spacing, and trailing periods only; 210,810 of those names appear on exactly one parcel. Concentration by recorded name:

- 947 names appear on 10 or more parcels. Together they hold 28,722 parcels (10.0 percent of all parcels, derived) and 8.3 percent of appraised value (derived).
- 280 names appear on 25 or more parcels: 19,067 parcels (6.6 percent, derived).
- 42 names appear on 100 or more parcels: 8,563 parcels (3.0 percent, derived).

The largest holders by parcel count are public and institutional names alongside builders: Metro Gov't WW Water & Sewer (595 parcels, $369,233,600), MDHA (592 parcels, $2,201,522,100), Legacy South, LLC (492 parcels, $37,322,300), Metropolitan Nashville Airport Authority (378 parcels, $334,273,400), and Regent Homes, LLC (364 parcels, $45,516,100). By appraised value, the largest recorded names are MDHA ($2,201,522,100 on 592 parcels) and Vanderbilt University, which appears under two recorded name strings - "VANDERBILT UNIVERSITY" ($1,541,591,000 on 78 parcels) and "VANDERBILT UNIVERSITY (THE)" ($1,540,192,500 on 7 parcels). The two-string case is printed as recorded; it is also the clearest illustration of this section's limit: name variants of one holder are counted separately, so recorded-name concentration is a floor for holders whose names vary across parcels, and two distinct holders sharing one name string would be counted together.

## Land use

Grouping the roll's LUDesc labels (90 distinct values, including one recorded misspelling, "VACANT RESIENTIAL LAND," counted with the vacant group):

- Single family: 156,760 parcels (54.4 percent, derived), 38.7 percent of appraised value (derived).
- Condominium: 55,931 parcels (19.4 percent, derived), 11.3 percent of value (derived).
- Vacant land: 28,740 parcels (10.0 percent, derived), 4.9 percent of value (derived).
- Commercial and other recorded uses: 16,791 parcels (5.8 percent, derived), 23.0 percent of value (derived).
- Multifamily (duplex, triplex, quadplex, and apartment labels): 8,652 parcels (3.0 percent, derived), 10.9 percent of value (derived).
- Industrial and warehouse: 2,018 parcels (0.7 percent, derived), 4.5 percent of value (derived).
- Institutional and public: 1,795 parcels (0.6 percent, derived), 4.0 percent of value (derived).
- Land use not recorded: 17,241 parcels (6.0 percent, derived), 2.7 percent of value (derived).

## Council districts

The roll's Council field records a district for 287,875 of the 287,928 parcels (53 carry none), across 35 districts after normalizing the field's zero-padded and unpadded spellings of the same district numbers. The share of parcels with an owner mailing address outside Davidson County varies by district:

- Highest: District 19 at 37.2 percent (10,647 parcels), District 2 at 22.1 percent (9,784 parcels), District 21 at 20.6 percent (8,513 parcels).
- Lowest: District 34 at 5.9 percent (7,980 parcels), District 23 at 8.3 percent (7,459 parcels), District 22 at 8.4 percent (7,983 parcels).

District 19 also holds the largest district total of appraised value, $41,701,425,528. These are parcel shares within each district, printed with their parcel counts; the brief makes no rate claim from them, because the roll carries no per-district exposure measure beyond the parcels themselves.

## What this might mean

One reading of the parcel-versus-value gap is that the parcels mailed outside the county are, on average, a different kind of parcel than the roll as a whole: the out-of-state group is 8.2 percent of parcels but 23.1 percent of appraised value, while its median parcel appraisal ($419,700) is close to the Davidson County median ($417,200). A median that close, with a value share that much larger, is consistent with the out-of-state value sitting in a smaller number of high-appraisal parcels - downtown and commercial parcels of the kind District 19 records - rather than spread evenly across the group.

The strongest alternative explanation is that mailing geography measures mail routing, not ownership residence or control. A Nashville resident can hold property through an entity that receives mail in Delaware or at a California headquarters; a national homebuilder's Nashville subdivisions mail to its home office; a local owner's trust can mail to an out-of-state trustee. On that reading, the 28.5 percent figure measures where the assessor's mail goes, and any share of it that is local owners with distant mailboxes is not separable from this dataset. The single-family subset (92.0 percent Davidson-mailed) and the same-address control (99.98 percent) bound that concern for houses; they do not remove it for commercial and institutional parcels.

## Who can act

- **Davidson County Trustee and the Assessor of Property**, who maintain and publish this roll: the lever is the published record itself - recording a mailing-country value consistently (64 parcels carry a blank OwnCountry against 56 recorded foreign) and resolving duplicate owner name strings of the Vanderbilt type would make ownership concentration readable without normalization guesswork. Cost class: low-cost operational change. Outcome measure: blank-field counts and distinct-name counts in this same Parcels view on a later pull.
- **Metro Council**, which receives assessor data for housing and tax policy: the lever is requesting the mailing-geography tabulation as a standing assessor product, by council district and land-use group, so debates that turn on who owns Nashville real estate start from the roll rather than from samples. Cost class: low-cost operational change (a recurring tabulation of an existing dataset). Outcome measure: the same tabulation in this Parcels view on a later pull, compared district by district with the shares printed here.
- **Metro Department of Housing and the Planning Department**: the lever is joining this roll, at the parcel key it already carries (STANPAR / ParID), to the permit and short-term-rental registers already published in this series, so repeat-owner parcels can be read against permitted activity. Cost class: budget decision (staff and data work; no figure is printed because the roll records none). Outcome measure: match rate and repeat-owner activity shares in the joined registers, printed with the join method.

## Methods

- Snapshot: Parcels view (Parcels_view, ArcGIS FeatureServer layer 0), Metropolitan Government of Nashville and Davidson County, pulled November 28, 2026; server count 287,928, pulled rows 287,928.
- Geography: mailing ZIP 5-digit prefix against the set of ZIP codes appearing as PropZip in this roll (39 ZIP codes, including ZIPs that cross the county boundary; a mailing address in a shared-boundary ZIP classifies as Davidson County, which can only overstate, not understate, the Davidson share). OwnCountry recorded and not US classifies as foreign before any state test. Shares use the full 287,928-parcel denominator; the unknown group (60 parcels) is printed, not dropped.
- Values: TotlAppr at or below zero, or blank, is unknown value (3,199 parcels). Value shares are computed over the $250,731,671,005 recorded on the 284,729 parcels with a positive appraisal. SalePrice is recorded on the roll but is not used for any figure in this brief: 56,293 parcels carry no parseable SalePrice and 41,934 record $0, and a recorded sale price is a historical transaction figure, not a current value.
- Owners: name strings normalized for case, repeated spaces, and trailing periods only. No entity resolution was performed.
- Land use: LUDesc grouped as printed in the land-use section; the recorded misspelling "VACANT RESIENTIAL LAND" (1,164 parcels) is counted in the vacant group and disclosed here.
- Council: the field's "05" and "5" spellings are the same district and are normalized to district numbers; 53 parcels carry no district.
- Exposure: the roll is the full parcel population, so parcel and value shares are population shares, not samples. No exposure rate beyond the roll itself is claimed.
- Full audit, join-hygiene, and verification records: verification.md and sources.md in this package; every figure reproduces from data/parcels_raw.csv.
