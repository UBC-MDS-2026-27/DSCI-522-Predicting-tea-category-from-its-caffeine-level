from pathlib import Path

import click
import pandas as pd
import pytest
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.drop_duplicate_teas import NAME_COLUMN, drop_duplicate_teas


def make_teas(rows):
    """Build mock tea data from (id, name, category) tuples."""
    return pd.DataFrame(rows, columns=["id", NAME_COLUMN, "category"])


def test_drop_duplicate_teas_keeps_first_listing_and_warns(capsys):
    data = make_teas([
        (1, "Pu'er", "dark"),
        (2, "Sencha", "green"),
        (3, "Puer", "dark"),  # same tea as id 1
    ])

    result = drop_duplicate_teas(data)

    assert result["id"].tolist() == [1, 2]
    warning = capsys.readouterr().err
    assert "1 duplicate teas found and removed" in warning
    assert "1 teas were listed more than once" in warning


def test_drop_duplicate_teas_handles_several_groups(capsys):
    data = make_teas([
        (1, "Lóngjǐng", "green"),
        (2, "Da Hong Pao", "oolong"),
        (3, "Longjing", "green"),     # same as id 1
        (4, "da-hong-pao", "oolong"), # same as id 2
        (5, "LONGJING ", "green"),    # same as id 1
        (6, "Earl Grey", "black"),
    ])

    result = drop_duplicate_teas(data)

    assert result["id"].tolist() == [1, 2, 6]
    warning = capsys.readouterr().err
    assert "3 duplicate teas found and removed" in warning
    assert "2 teas were listed more than once" in warning


def test_drop_duplicate_teas_returns_data_unchanged_when_no_duplicates(capsys):
    # Edge case: nothing to drop, so no warning either
    data = make_teas([
        (1, "Sencha", "green"),
        (2, "Assam", "black"),
    ])

    result = drop_duplicate_teas(data)

    pd.testing.assert_frame_equal(result, data)
    assert capsys.readouterr().err == ""


def test_drop_duplicate_teas_empty_data():
    # Edge case: no rows at all
    data = make_teas([])
    result = drop_duplicate_teas(data)
    assert result.empty


def test_drop_duplicate_teas_does_not_change_the_input():
    data = make_teas([
        (1, "Sencha", "green"),
        (2, "sencha", "green"),
    ])
    original = data.copy()

    drop_duplicate_teas(data)

    pd.testing.assert_frame_equal(data, original)


def test_drop_duplicate_teas_stops_on_conflicting_categories():
    # Error: the same tea is labelled both green and oolong
    data = make_teas([
        (1, "Tie Guan Yin", "oolong"),
        (2, "Tiě Guān Yīn", "green"),
        (3, "Sencha", "green"),
    ])

    with pytest.raises(click.ClickException) as error:
        drop_duplicate_teas(data)

    message = error.value.message
    assert "different tea categories" in message
    assert "Tie Guan Yin" in message
    assert "Sencha" not in message  # only the conflicting teas are listed


def test_drop_duplicate_teas_stops_when_name_column_is_missing():
    # Error: the raw data uses a different column name
    data = pd.DataFrame({"id": [1], "name": ["Sencha"], "category": ["green"]})

    with pytest.raises(KeyError):
        drop_duplicate_teas(data)