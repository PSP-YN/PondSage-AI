# Evidence and data-source register

## FWI_ARA_FARM_DATA_2026

- **Title:** FWI Farm Data — India (June 2021–August 2026)
- **Publisher:** Fish Welfare Initiative, Alliance for Responsible Aquaculture
- **Canonical source:** https://github.com/fish-welfare-initiative/fwi-farm-data-india
- **Source file:** `data/water_quality.csv`
- **Version/commit used for initial build:** `2013b52dfd7f04f54410c813c1fe64f76ec04a3c`
- **Access date:** 19 December 2026
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Licence URL:** https://creativecommons.org/licenses/by/4.0/
- **Attribution:** Fish Welfare Initiative. (2026). *FWI Farm Data — India (June 2021–August 2026).* https://github.com/fish-welfare-initiative/fwi-farm-data-india
- **Use:** A narrow research task to reproduce the source's historical `Is WQ in range?` label from water-quality measurements. The source repository's data dictionary defines the field and documents changes to ammonia measurement methods and historical acceptable ranges.
- **Applicability:** Observations from the ARA programme in Eluru and Nellore, Andhra Pradesh. Do not generalize the source label to Karnataka, all species, all culture systems, or universal water safety.
- **Exclusions:** The separately published retracted Nellore data file is not used. The preprocessing script stops if the main CSV contains Nellore records dated on or after 1 November 2024. Pond IDs are used only for group splitting and not exported. Staff names, free-text notes, corrective-action details/amounts, and post-action outcomes are excluded.
- **Limitations:** The label is a programme-specific operational classification, not an independently adjudicated fish-health ground truth. Measurement methods and thresholds changed over time. See `docs/FWI_DATASET_CARD.md`.

## FAO freshwater fish-culture training materials (context only)

- **Titles:** `Improving Pond Water Quality` and `Monitoring, Record Keeping, Accounting and Marketing`.
- **URLs:** https://www.fao.org/fishery/docs/CDrom/FAO_Training/FAO_Training/General/x6709e/x6709e02.htm and https://www.fao.org/fishery/docs/CDrom/FAO_Training/FAO_Training/General/x6709e/x6709e16.htm
- **Use:** Context for product discovery and source selection only. These legacy training pages are not included in the current training dataset and no numeric thresholds or treatment instructions are extracted into the model.
- **Rights note:** FAO states that adaptation/translation and commercial reuse rights may require permission. The startup must obtain the appropriate permission before adapting these materials into a commercial knowledge base or training corpus.

## Rejected synthetic pilot

- **Source:** Adaption-generated 20-row English freshwater-aquaculture pilot.
- **Status:** Rejected for training and publication. Provider score declined from 9.0 to 8.6, and the generated answers require source and expert review. The file is not part of the current dataset or model training pipeline.

## Numeric threshold policy

No numeric water-quality thresholds may be presented as universal or applied in the farmer-facing app without source, species/system/geography applicability, method, date, units, and qualified fisheries review. The current research classifier predicts only the FWI source programme's historical flag.
