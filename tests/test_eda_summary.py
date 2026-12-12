import pandas as pd
import pytest

import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.eda_summary import summary_table

# Normal Case 1: check the correct columns and aggregation occurs
def test_summary_table_multiple_categories():
    """Test summary statistics for multiple tea categories."""
    tea_data = pd.DataFrame({
        "category": ["Green Tea", "Green Tea", "Black Tea", "Black Tea"],
        "caffeine_level": ["low", "low", "moderate", "high"],
        "body": ["light", "light", "full", "medium"],
        "oxidation_level": [0.02, 0.04, 0.7, 0.95]
    })

    result = summary_table(tea_data)

    assert len(result) == 2
    assert list(result.columns) == [
        "category",
        "count",
        "most_frequent_caffeine",
        "most_frequent_body",
        "mean_oxidation"
    ]

    green = result[result["category"] == "Green Tea"].iloc[0]
    assert green["count"] == 2
    assert green["most_frequent_caffeine"] == "low"
    assert green["most_frequent_body"] == "light"
    assert green["mean_oxidation"] == 0.03

# Normal Case 2: check the mode and mean calculations are correct
def test_summary_table_calculates_mode_and_mean():
    """Test that the function correctly calculates modes and mean."""
    tea_data = pd.DataFrame({
        "category": ["Oolong Tea", "Oolong Tea", "Oolong Tea"],
        "caffeine_level": ["moderate", "high", "moderate"],
        "body": ["medium", "full", "medium"],
        "oxidation_level": [0.15, 0.5, 0.25]
    })

    result = summary_table(tea_data)

    assert result.iloc[0]["count"] == 3
    assert result.iloc[0]["most_frequent_caffeine"] == "moderate"
    assert result.iloc[0]["most_frequent_body"] == "medium"
    assert result.iloc[0]["mean_oxidation"] == 0.3

# Edge Case 1: check how missing observations are handled for mode and mean
def test_summary_table_missing_obs():
    """Test edge case with only one observation per category."""
    tea_data = pd.DataFrame({
        "category": ["White", "White"],
        "caffeine_level": ["low", "low"],
        "body": [None, "light"],
        "oxidation_level": [0.4, None]
    })

    result = summary_table(tea_data)

    assert len(result) == 1
    assert result.iloc[0]["count"] == 2
    assert result.iloc[0]["most_frequent_caffeine"] == "low"
    assert result.iloc[0]["most_frequent_body"] == "light"
    assert result.iloc[0]["mean_oxidation"] == 0.4

# Error Case 1: what happens if data is missing required column
def test_summary_table_missing_required_column():
    """Test error case when a required column is missing."""
    tea_data = pd.DataFrame({
        "category": ["Green", "Black"],
        "caffeine_level": ["Low", "High"],
        "body": ["Light", "Full"]
    }) # missing oxidation level

    with pytest.raises(KeyError):
        summary_table(tea_data)