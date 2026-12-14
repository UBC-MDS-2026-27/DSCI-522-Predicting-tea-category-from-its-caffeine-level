.DELETE_ON_ERROR:
# .PHONY targets are not tied to files.
.PHONY: all publish clean
all: publish

# Download the raw CSV
data/raw/chinese-tea-dataset.csv: scripts/download_data.py
	uv run python scripts/download_data.py --url https://chinatea.house/data/chinese-tea-dataset.csv --write-to data/raw

# Split and validate the raw data
data/processed/tea_train.csv data/processed/tea_test.csv: data/raw/chinese-tea-dataset.csv scripts/validate_split_data.py
	uv run python scripts/validate_split_data.py --raw-data data/raw/chinese-tea-dataset.csv --write-to data/processed --seed 522

# Generate the EDA
results/tables/eda_summary_table.csv results/figures/caffeine_by_tea_category.png: data/processed/tea_train.csv scripts/eda.py
	uv run python scripts/eda.py --train-data data/processed/tea_train.csv --write-table-to results/tables --write-figure-to results/figures

# Train the three models and write the score table
results/tables/model_result.csv results/models/Dummy.pkl results/models/Caffeine-Only\ Decision\ Tree.pkl results/models/Full\ Decision\ Tree.pkl: data/processed/tea_train.csv data/processed/tea_test.csv scripts/analyze_model.py scripts/validate_split_data.py
	uv run python scripts/analyze_model.py --load-train data/processed/tea_train.csv --load-test data/processed/tea_test.csv --output results

# Generate the model-comparison chart, caffeine distribution chart, and confusion matrices.
results/figures/validation_accuracy_chart.png results/figures/caffeine_level_distribution_chart.png results/tables/confusion_matrix.csv results/tables/full_confusion_matrix.csv: data/processed/tea_train.csv results/tables/model_result.csv results/models/Dummy.pkl results/models/Caffeine-Only\ Decision\ Tree.pkl results/models/Full\ Decision\ Tree.pkl scripts/get_result.py
	uv run python scripts/get_result.py --load-train data/processed/tea_train.csv --load-score results/tables/model_result.csv --output results

# Render the whole Quarto website, including the report HTML and PDF.
docs/index.html: _quarto.yml .nojekyll README.md index.qmd about.qmd \
	reports/tea-category-predictor.qmd reports/references.bib \
	results/tables/eda_summary_table.csv \
	results/tables/model_result.csv \
	results/tables/confusion_matrix.csv \
	results/tables/full_confusion_matrix.csv \
	results/figures/caffeine_by_tea_category.png \
	results/figures/validation_accuracy_chart.png \
	results/figures/caffeine_level_distribution_chart.png
	uv run quarto render
	touch docs/.nojekyll

publish: docs/index.html

# Remove all generated pipeline artifacts, including the complete docs directory.
clean:
	rm -rf data/raw/
	rm -rf data/processed/
	rm -rf results/
	rm -rf docs/
	rm -rf .quarto
	rm -rf reports/tea-category-predictor_files
	rm -rf reports/tea-category-predictor.html reports/tea-category-predictor.pdf
