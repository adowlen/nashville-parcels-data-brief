# Reviewer notes - Nashville Parcels / Assessor ownership roll, 2026-11-28

## Thesis (recorded BEFORE analysis, story gate section 13.1)
Most Nashville parcels carry a Davidson County mailing address, but a substantial share of total appraised value is mailed to owners outside the county, and a small set of repeat owners holds a disproportionate share of parcels and value.

## Claims most likely to be challenged
- Mailing address is a proxy for owner location, not proof of residence or of where an owner lives; corporate owners mail to registered agents, PO boxes, and headquarters.
- Owner concentration uses the recorded Owner name string, normalized only for case and spacing; spelling variants of the same holder would understate concentration, and distinct holders sharing a name would overstate it.
- Appraised value (TotlAppr) is the assessor's appraisal, not market value or sale price.

## Surprises / incomplete checks
- Surprise: the out-of-state group's median parcel appraisal ($419,700) is nearly identical to the Davidson County median ($417,200) while its value share (23.1%) is nearly triple its parcel share (8.2%) - the value concentration sits in a high-appraisal tail, not in a generally pricier group. The brief states this in "What this might mean" as a possibility, not a finding.
- Vanderbilt University appears under two recorded name strings with near-equal values ($1,541,591,000 and $1,540,192,500); printed as recorded. Whether the two strings represent distinct holdings or a roll duplication cannot be determined from this dataset - flagged here, not resolved.
- Cold-reader gate: dispatched at build; result recorded in verification.md when returned (pending at assembly).
- First use of the Parcels view dataset in this series - flagged per section 11.3.
