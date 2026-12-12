# Change Log

## Milestone 4

### Fixes from earlier Milestone's feedback

-   **TA, Milestone 1:** 
   - `CODE_OF_CONDUCT.md`: Updated overall format to make it more structured and explicit on what are acceptable and unacceptable behaviours. Expanded Consequences and Reporting section to be more structured. (commit: https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/commit/07e7bcbc5b5f8b03a9ec0db78634df69c8ceecd7)
   - Summary sections: Updated both in `tea-category-predictor.qmd` and `README.md` to be one paragraph, removed list-like sentences, reordered and split long sentences. (commit: https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/commit/38054dddb7790cfb9c4a6cfc4fa0bef423ab5a27)
   - Introduction section: Expanded introduction to define not well-known vocabulary for readers (e.g., caffiene level, body, oxidation level). (commit: https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/commit/782e41a78a9a5f99d0ddd95fc9593129fa5b8362)
   - Baseline Model Methods section: Expanded this section to mention class imbalance and that our data split is stratified as our attempt handle this imbalance. (commit: https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/commit/86d29ed30c305f2772942299d9e6bbfa55cfd66b)
   - Fixed typos and grammar errors. (commit: https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/commit/b01ccf0e1d267e9add550f5590bd02fc479b84e5)

### Fixes from Peer Rreview

- **Reviewer: @MasterJJJJ:** The statement that it always predicts oolong could be revised.
    Change "always" to "usually" in branch. (commit: https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/commit/fee264ab3880aa7f134919dc3bf627eee3c3cbda)
- **Reviewer: @MasterJJJJ:** Updated NaN in table.
    Add `df.fillna("Not Evaluated")` in `analyze_model`. (commit: https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/commit/5f2b7e684b154734604ba894a694d9a92958c305)
- **Reviewer: @MasterJJJJ:** Fixed mismatching mean validation accuracy.
    Update the validation accuray for Validation Accuracy Comparison in the report to 40.7 by calling the value from the table.
- **Reviewer: @ceilidhtorrance:** Updated README to include a Docker set up section for readers that may be unfamiliar with Docker. (commit: https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/commit/ed89ea4a3b4430150b8170c11ac6cb6d0d1138b8)
- **Reviewer: @ceilidhtorrance:** Expand real-world application of analysis in Introduction and Discussion. (commit: https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/commit/70a0ed0f2cfad7b59c828c050fdf0a50aa5513ef)
- **Reviewer: @audst:** Updated README's Summary section to include more accurate values for accuracy percentages. (commit: https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/commit/68eca7d3ddbab4267a01005049d3ff5102cc1514)
- **Reviewer: @audst:**: Added duplicate row checks in validation script, and updated test score values as needed.
- **Reviewer: @audst:**: Added test set size in table caption under Analysis of Misclassification section, and expanded on how predictions are impacted by rarity of certain categories. (commit: https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/commit/118fcb1c272b9645f5f6bda4e5596cc0a431d381)
- **Reviewer: @atinukewi:** Expand future works section.
- **Reviewer: @audst:** Converted values from hard-coded numbers to inline code to resolve inconsistencies in reported CV accuracy scores. (commit: [6d29e0125c0f6c789cdfbe10d1315fdbaec4b289](https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/commit/6d29e0125c0f6c789cdfbe10d1315fdbaec4b289))

### Other general fixes:
- Fixed erroneous back-tick in `CONTRIBUTING.md` code block.
- `README.md` explains how to run the analysis with make all, start again with make clean, and run the tests, instead of listing every script.
- `CONTRIBUTING.md` explains how to add a function and publish the report with Make.

### Added
- A Makefile that runs the whole analysis, renders the report and publishes it with make all, and deletes what it made with make clean.
- Five functions in src/, one per team member, used by the scripts, with pytest tests in tests/.
- pytest in the environment.

