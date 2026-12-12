
import pandas as pd
import pytest
import altair as alt

import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.eda_figure import distribution_plot

# NOrmal Case 1: confirm it returns a circle chart
def test_distribution_plot_returns_altair_chart():
    """Test that the function returns an Altair chart."""
    tea_data = pd.DataFrame({
        "category": ["Green Tea", "Black Tea", "White Tea"],
        "caffeine_level": ["low", "moderate", "high"]
    })

    result = distribution_plot(tea_data)

    assert isinstance(result, alt.Chart)
    assert result.mark == "circle"

# Normal Case 2: check the title, labels, and size are applied correctly
def test_distribution_plot_chart_properties():
    """Test chart title, dimensions, and axis encodings."""
    tea_data = pd.DataFrame({
        "category": ["Green Tea", "Green Tea", "Black Tea", "White Tea"],
        "caffeine_level": ["low", "moderate", "high", "low"]
    })

    result = distribution_plot(tea_data)

    chart_dict = result.to_dict()

    assert chart_dict["title"] == "Tea Category Distribution by Caffeine Level"
    assert chart_dict["width"] == 120
    assert chart_dict["height"] == 200
    assert chart_dict["encoding"]["x"]["title"] == "Caffeine Level"
    assert chart_dict["encoding"]["y"]["title"] == "Tea Category"

# Edge Case 1: single observation - should still make a plot with one circle
def test_distribution_plot_single_observation():
    """Test edge case with only one observation."""
    tea_data = pd.DataFrame({
        "category": ["White Tea"],
        "caffeine_level": ["low"]
    })

    result = distribution_plot(tea_data)

    assert isinstance(result, alt.Chart)
    assert result.mark == "circle"
    assert len(result.data) == 1

# Error Case 1: neccessary data is missing
def test_distribution_plot_missing_required_column():
    """Test error case when a required column is missing."""
    tea_data = pd.DataFrame({
        "category": ["Green", "Black"]
        # missing caffeine_level column
    })

    with pytest.raises(KeyError, match="Missing required columns"):
        distribution_plot(tea_data)
