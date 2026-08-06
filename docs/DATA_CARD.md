# Data Card

## Dataset identity

- **Working name:** SkinDisNet (as referenced by the supplied notebooks)
- **Source URL:** `REPLACE_ME`
- **Version/date accessed:** `REPLACE_ME`
- **License/terms:** `REPLACE_ME`
- **Citation:** `REPLACE_ME`

Do not publish the repository until the dataset source and redistribution terms are verified.

## Expected fields

The refactored pipeline requires:

| Field | Purpose |
|---|---|
| `Image_id` | maps metadata to a raw image file |
| `Patient_id` | prevents patient overlap across partitions |
| `Diagnosis` | six-class target label |
| `Age` | the only active non-image feature |

The legacy notebooks allocate 44 metadata values but populate only the first with normalized age.

## Cohort notes from notebook outputs

The notebooks report approximately 1,710 metadata records, 416 unique patients, and 1,656 matched raw images in one audit cell. These counts have not been independently reproduced because the dataset was not supplied with this repository.

## Partitioning

Use `scripts/prepare_manifest.py` to generate one patient-grouped split. The output manifest and summary are intentionally ignored by Git because they may contain local paths and potentially sensitive identifiers.

## Known risks

- severe class imbalance;
- very small rare-class support in some candidate splits;
- multiple images per patient;
- possible demographic and acquisition-domain bias;
- uncertain label provenance and diagnostic confirmation;
- unknown consent, privacy, and intended-use restrictions until the source documentation is completed;
- potential duplicate or near-duplicate images;
- missing age values.

## Required pre-publication checks

- verify dataset license and citation;
- document country, sites, devices, time period, and inclusion criteria;
- quantify images and patients per class and partition;
- inspect duplicates and near duplicates at patient and image levels;
- document age missingness and range;
- assess demographic representation where legally and ethically permissible;
- confirm that no identifiable image or metadata is committed;
- publish only de-identified split hashes or synthetic examples when required.

## Intended use

Methodological research on precision robustness in multimodal representation learning.

## Out-of-scope use

Clinical diagnosis, triage, treatment selection, autonomous decision-making, or deployment without regulatory, ethical, and external validation processes.
