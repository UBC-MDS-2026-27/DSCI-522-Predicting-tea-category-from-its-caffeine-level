# Changelog

## Fixes from earlier Milestone's feedback (Milestone 4)

-   **TA, Milestone 1:** 
   - `CODE_OF_CONDUCT.md`: Updated overall format to make it more structured and explicit on what are acceptable and unacceptable behaviours. Expanded Consequences and Reporting section to be more structured.
   - Summary sections: Updated both in `tea-category-predictor.qmd` and `README.md` to be one paragraph, removed list-like sentences, reordered and split long sentences.
   - Introduction section: Expanded introduction to define not well-known vocabulary for readers (e.g., caffiene level, body, oxidation level).
   - Baseline Model Methods section: Expanded this section to mention class imbalance and that our data split is stratified as our attempt handle this imbalance. 
   - Fixed typos and grammar errors.

## Fixes from Peer Rreview

- **Reviewer: @MasterJJJJ:** The statement that it always predicts oolong could be revised.
    Change "always" to "usually" in branch.
- **Reviewer: @MasterJJJJ:** Updated NaN in table.
    Add `df.fillna("Not Evaluated")` in `analyze_model`.
- **Reviewer: @MasterJJJJ:** Fixed mismatching mean validation accuracy.
    Update the validation accuray for Validation Accuracy Comparison in the report to 40.7 by calling the value from the table.
- **Reviewer: @ceilidhtorrance:** Updated README to include a Docker set up section for readers that may be unfamiliar with Docker.
- **Reviewer: @ceilidhtorrance:** Expand real-world application of analysis in Introduction and Discussion.
- **Reviewer: @audst:** Updated README's Summary section to include more accurate values for accuracy percentages.
- **Reviewer: @audst:**: Added duplicate row checks in validation script, and updated test score values as needed.
- **Reviewer: @audst:**: Added test set size in table caption under Analysis of Misclassification section, and expanded on how predictions are impacted by rarity of certain categories.
- **Reviewer: @atinukewi:** Expand future works section.

## Other general fixes:
- Fixed erroneous back-tick in `CONTRIBUTING.md` code block.