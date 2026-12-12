.PHONY: all publish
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

analysis/tea-category-predictor.html analysis/tea-category-predictor.pdf: analysis/tea-category-predictor.qmd \
	results/tables/eda_summary_table.csv \
	results/tables/model_result.csv \
	results/tables/confusion_matrix.csv \
	results/tables/full_confusion_matrix.csv \
	results/figures/caffeine_by_tea_category.png \
	results/figures/validation_accuracy_chart.png \
	results/figures/caffeine_level_distribution_chart.png
	uv run quarto render analysis/tea-category-predictor.qmd

# Publish the rendered HTML report
docs/index.html: analysis/tea-category-predictor.html
	mkdir -p docs
	cp analysis/tea-category-predictor.html docs/index.html
	touch docs/.nojekyll

publish: docs/index.html

# Remove generated pipeline artifacts while retaining the docs directory.
clean:
	rm -rf data/processed/
	rm -rf results/
	rm -rf analysis/tea-category-predictor.html analysis/tea-category-predictor.pdf analysis/tea-category-predictor_files
	rm -rf docs/index.html .quarto
	rm -rf docs/.nojekyll
