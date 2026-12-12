"""Train three classification models and calculate cross validation scores.

Fit and tune decision tree models for optimal max_depth hyperparamter. Compare dummy 
classifier results with caffeine-only decision tree and more complex decision tree.
"""

import click
from pathlib import Path
import pandas as pd
import pickle
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.model_result import ModelResult


@click.command()
@click.option("--cv", default=3, help="Number of cross-validation folds.")
@click.option("--scoring", default="accuracy", help="Scoring method for model evaluation.")
@click.option("--seed", default=42, help="Random state for reproducibility.")
@click.option("--load-train", default="./data/processed/tea_train.csv", help="Path to the input CSV file.")
@click.option("--load-test", default="./data/processed/tea_test.csv", help="Path to the test CSV file.")
@click.option("--output", default="./results/", help="Directory to the output files.")
def analyze(cv, scoring, seed, load_train, load_test, output):
    """Train and compare tea-category models, then save their scores.

    The command loads training and test CSV files, fits a most-frequent
    baseline and two decision-tree configurations, selects the model with the
    highest cross-validation score, evaluates it on the test set, and writes
    the resulting scores to a CSV table.

    Parameters
    ----------
    cv : int
        Number of cross-validation folds.
    scoring : str
        Scikit-learn scoring name used for model evaluation.
    seed : int
        Random seed used to make decision-tree training reproducible.
    load_train : str
        Path to the training CSV file.
    load_test : str
        Path to the test CSV file.
    output : str
        Destination path for the model-results CSV file.
    """
    data = pd.read_csv(load_train)
    X_train = data.drop("category", axis=1)
    y_train = data["category"]

    results = ModelResult(cv=cv, scoring=scoring, random_state=seed)

    results.fit_dummy(X_train, y_train)
    results.fit_decision_tree(X_train, y_train)
    results.fit_full_decision_tree(X_train, y_train)

    test_data = pd.read_csv(load_test)
    X_test = test_data.drop("category", axis=1)
    y_test = test_data["category"]
    results.test_best_model(X_test, y_test)

    # Convert the model results dictionary to a DataFrame and save it to a CSV file.
    table_path = Path(output)/"tables"
    image_path = Path(output)/"figures"
    model_path = Path(output)/"models"
    table_path.mkdir(parents=True, exist_ok=True)
    image_path.mkdir(parents=True, exist_ok=True)
    model_path.mkdir(parents=True, exist_ok=True)

    df = pd.DataFrame.from_dict(results.scores, orient="index")
    df = df.astype(object)
    df = df.where(pd.notna(df), "Not Evaluated")
    df.to_csv(table_path/"model_result.csv")

    # Save all trained models to the models directory
    for model_name, model in results.models.items():
        model_file = model_path/f"{model_name}.pkl"
        with open(model_file, "wb") as f:
            pickle.dump(model, f)

    return X_train, y_train, results, table_path, image_path


if __name__ == "__main__":
    analyze()