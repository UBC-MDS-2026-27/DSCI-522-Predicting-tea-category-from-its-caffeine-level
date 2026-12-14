# DSCI 522: Predicting tea category from its caffeine level

**DSCI 522 Team 12**

Authors: **Clarissa Nada Dahjan, Julia Gorospe, Kangju Sun, Yingwen Liu**

## Summary

In this project we ask whether a Chinese tea's caffeine level can predict its category: green, white, yellow, oolong, black, dark, pu'er or scented tea. Shops and drinkers often treat tea type as a guide to caffeine. So if the category can't be recovered from caffeine, that rule of thumb is unreliable, and people limiting caffeine should not rely on tea type alone. Using [the Chinese Tea Dataset](https://chinatea.house/dataset/), which describes 136 named Chinese teas, we train a decision tree classifier with caffeine level (low, moderate or high) as its only predictor. We compare it against two models: a baseline that always predicts the most common category (oolong, 25% of teas), and a decision tree that uses caffeine level, body and oxidation level. We found that the caffeine-only tree reached a cross-validation accuracy of 40.7%, only slightly above the baseline's 25%. The three-feature tree performed best, with 88.0% cross-validation accuracy and 75.0% accuracy on the held-out test set. The analysis has several limits. Caffeine is recorded as a coarse three-level label rather than a measured amount, and most teas (69%) are labelled "moderate". The dataset is also small, two categories are rare (4 yellow and 9 dark teas), and several teas appear twice under different spellings. 

## Report

The final report is available in [HTML format](https://ubc-mds-2026-27.github.io/DSCI-522-Predicting-tea-category-from-its-caffeine-level/reports/tea-category-predictor.html) and [PDF format](https://ubc-mds-2026-27.github.io/DSCI-522-Predicting-tea-category-from-its-caffeine-level/reports/tea-category-predictor.pdf).

Also available online at [GitHub Pages](https://ubc-mds-2026-27.github.io/DSCI-522-Predicting-tea-category-from-its-caffeine-level/).

## Dependencies

We use [Docker](https://www.docker.com/) to run the analysis with the same software and package versions. The image is published on Docker Hub at [xilillusion/dsci-522-predicting-tea-category-from-its-caffeine-level](https://hub.docker.com/r/xilillusion/dsci-522-predicting-tea-category-from-its-caffeine-level).

This installs uv, Quarto, and Python with the packages listed in [`pyproject.toml`](https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/blob/main/pyproject.toml) where exact versions are locked in [`uv.lock`](https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/blob/main/uv.lock).

## Running the Project

Before continuing, check the [Dependencies](#dependencies) section for how this project uses Docker and Docker images.

If this is your first time running the project, install and start [Docker](https://docs.docker.com/engine/install/) or [Docker Desktop](https://docs.docker.com/desktop/).

### Before you start: install and start Docker

You only need to do this once per computer. You also need [Git](https://git-scm.com/downloads) to clone the repository.

**On Mac or Windows:**

1. Download and install [Docker Desktop](https://docs.docker.com/desktop/) for your operating system. On Windows, let the installer turn on WSL 2 if it asks, and restart your computer if prompted.
2. Open Docker Desktop and accept the terms of service. You can skip signing in.
3. Wait until the status in the bottom-left corner of the Docker Desktop window shows **Engine running**. This can take a minute the first time. Docker Desktop must stay open while you run the commands below.

### After Docker set up

Then, clone this repository and move into it:

   ``` bash
   git clone https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level.git
   cd DSCI-522-Predicting-tea-category-from-its-caffeine-level
   ```

Once cloned, execute the following commands from the root of this repository.

### 1. Make an ssh key

If you don't have an ssh key yet, make one with the following command and press Enter at each question that it prompts you. This key is what gives you access to the Docker container.

``` bash
ssh-keygen -t ed25519
```

### 2. Download the Docker image

Download the [image](https://hub.docker.com/r/xilillusion/dsci-522-predicting-tea-category-from-its-caffeine-level)

``` bash
docker compose pull
```

### 3. Run the analysis

The repository root contains a `Makefile` that runs the complete pipeline, tracks which files have changed, and renders the complete Quarto website into `docs/`. This includes `docs/index.html`, `docs/about.html`, and the report in HTML and PDF formats under `docs/reports/`. Because the rules use real file dependencies, Make reruns only downstream steps whose inputs or scripts have changed.

To build the complete website directly:

``` bash
docker compose run --rm analysis-env make all
```

To rebuild only the website after analysis outputs already exist:

``` bash
docker compose run --rm analysis-env make publish
```

To remove generated pipeline artifacts and start fresh, use:

``` bash
docker compose run --rm analysis-env make clean
```

After cleaning, `make all` rebuilds and republishes everything.

### 4. (Optional) Run the analysis step by step

Alternatively, use the Makefile targets to generate the pipeline outputs one stage at a time:

First, download the raw data from the [Chinese Tea Dataset](https://chinatea.house/dataset/) (you need an internet connection). If `data/raw/chinese-tea-dataset.csv` already exists, Make skips the download:

``` bash
docker compose run --rm analysis-env make data/raw/chinese-tea-dataset.csv
```

Next, validate the data and split it into training and test sets:

``` bash
docker compose run --rm analysis-env make data/processed/tea_train.csv
```

Then make the summary table and figure for the exploratory data analysis:

``` bash
docker compose run --rm analysis-env make results/tables/eda_summary_table.csv
```

Fit the baseline and the two decision tree models, compare them with cross-validation, and save the best model result:

``` bash
docker compose run --rm analysis-env make results/tables/model_result.csv
```

Make the result figures and confusion matrices from the saved models:

``` bash
docker compose run --rm analysis-env make results/tables/full_confusion_matrix.csv
```

The scripts replace the files in `data/` and `results/`. Make reruns a stage only when one of that stage's input data or scripts have changed. To see what arguments a script accepts, run it with `--help`.

Finally, render and publish the complete website:

``` bash
docker compose run --rm analysis-env make publish
```

The report shows the figures and tables in `results/` and computes nothing itself. It is rendered as part of the website into `docs/reports/tea-category-predictor.html` and `docs/reports/tea-category-predictor.pdf`, with the website copied into `docs/`.


## Running Tests

```bash
docker compose run --rm analysis-env uv run python -m pytest
```

## Contributing
Please see [CONTRIBUTING.md](https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/blob/main/CONTRIBUTING.md) if you are interested in changing any part of this repository (e.g., update the analysis, the published report, or add a package).


## AI Usage Statement

We used a mix of Claude and ChatGPT to help with data analysis, explain the logic, review our workflow, and check our code. All code and suggested changes were reviewed and tested by team members before being pushed to the repository. We take full responsibility for the content of this repository.

Example prompts:

- "Explain the logic of this code."
- "Check if our analysis steps make sense."
- "Check the Python code for errors."
- "Can you proofread this sentence to check if it makes sense, and if it is an effective statement?"

## License

Code within the Tea Category Predictor report is licensed under the MIT License, and the report's contents are licensed under the CC BY-NC-ND 4.0. If reusing or mentioning contents in this report, please provide attribution and link to this repository. Please see our [license document](https://github.com/UBC-MDS-2026-27/DSCI-522-Predicting-tea-category-from-its-caffeine-level/blob/main/LICENSE.md) for more details

## References
Chen, L., Liu, F., Yang, Y., Tu, Z., Lin, J., Ye, Y., Xu, P. (2021). Oxygen-enriched fermentation improves the taste of black tea by reducing the bitter and astringent metabolites. *Food Research International, 148, Article 110613. Available from: https://doi.org/10.1016/j.foodres.2021.110613

China Tea House. Chinese Tea Dataset. Accessed Nov 16, 2026. Available from: <https://chinatea.house/dataset/>

Oliveira, Rafaela. (2012). Quantification of catechins and caffeine from green tea (Camellia sinensis) infusions, extract, and ready-to-drink beverages. Food Science and Technology. 32. 163-166. 10.1590/S0101-20612012005000009. 

Yong, L., Song, Y., Xiao, X., Sui, H., Xu, H., Tan, R., Yang, X., Song, J., Li, J., & Wei, S. (2022). Quantitative probabilistic assessment of caffeine intake from tea in Chinese adult consumers based on nationwide caffeine content determination and tea consumption survey. *Food and Chemical Toxicology, 165*, Article 113102. <https://doi.org/10.1016/j.fct.2022.113102>

Zhang, S., Jin, J., Chen, J., Ercisli, S., & Chen, L. (2022). Purine alkaloids in tea plants: Component, biosynthetic mechanism and genetic variation. *Beverage Plant Research, 2*, Article 13. <https://doi.org/10.48130/BPR-2022-0013>

