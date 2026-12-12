import pandas as pd
import pytest

import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.model_result import ModelResult


@pytest.fixture
def toy_tea_data():
    """Create small training and test sets for a focused model test."""
    # Training data combines caffeine, body, and oxidation features with tea categories.
    train = pd.DataFrame(
        {
            "caffeine_level": ["low", "low", "moderate", "moderate",
                               "high", "high", "low", "low",
                               "moderate", "moderate", "high", "high"],
            "body": ["light", "light", "medium", "medium",
                     "full", "full", "light", "light",
                     "medium", "medium", "full", "full"],
            "oxidation_level": [0.1, 0.2, 0.4, 0.5,
                                0.8, 0.9, 0.1, 0.2,
                                0.4, 0.5, 0.8, 0.9],
            "category": ["Green Tea"] * 6 + ["Black Tea"] * 6,
        }
    )

    # Test data provides a separate set of caffeine, body, and oxidation features with known tea categories.
    test = pd.DataFrame(
        {
            "caffeine_level": ["low", "moderate", "high", "moderate"],
            "body": ["light", "medium", "full", "medium"],
            "oxidation_level": [0.1, 0.4, 0.8, 0.5],
            "category": ["Green Tea", "Green Tea", "Black Tea", "Black Tea"],
        }
    )

    return train, test


def test_model_result_with_toy_data(toy_tea_data):
    train, test = toy_tea_data

    # Initialize the ModelResult with cross-validation, scoring method, and random state.
    results = ModelResult(cv=2, scoring="accuracy", random_state=522)

    # Fit a dummy model that predicts the most frequent class.
    results.fit_dummy(
        train.drop(columns="category"),
        train["category"],
    )
    # Fit a decision tree model using only the caffeine_level feature.
    results.fit_decision_tree(
        train.drop(columns="category"),
        train["category"],
    )
    # Fit a full decision tree model using all features.
    results.fit_full_decision_tree(
        train.drop(columns="category"),
        train["category"],
    )

    # Check if all expected models are trained.
    assert set(results.models) == {
        "Dummy",
        "Caffeine-Only Decision Tree",
        "Full Decision Tree",
    }

    # Test the best model on the test set and evaluate its performance.
    results.test_best_model(
        test.drop(columns="category"),
        test["category"],
    )

    # Ensure the best model is one of the trained models and has a valid test score.
    assert results.best_model_name in results.models
    assert "Test Score" in results.scores[results.best_model_name]
    assert 0 <= results.scores[results.best_model_name]["Test Score"] <= 1

def test_model_result_before_fitting_is_edge_case(toy_tea_data):
    """test_best_model should safely do nothing before a model is fitted."""
    _, test = toy_tea_data
    results = ModelResult(cv=2, scoring="accuracy", random_state=522)

    results.test_best_model(
        test.drop(columns="category"),
        test["category"],
    )

    assert results.best_model_name is None
    assert results.scores == {}
    assert results.models == {}


def test_model_result_rejects_too_many_cv_folds(toy_tea_data):
    """Too many folds for the available observations should raise an error."""
    train, _ = toy_tea_data
    results = ModelResult(cv=20, scoring="accuracy", random_state=522)

    with pytest.raises(ValueError):
        results.fit_decision_tree(
            train.drop(columns="category"),
            train["category"],
        )