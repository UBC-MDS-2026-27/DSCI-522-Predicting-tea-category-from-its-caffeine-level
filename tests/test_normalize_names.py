from pathlib import Path

import click
import pandas as pd
import pytest
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.drop_duplicate_teas import NAME_COLUMN, normalize_names


def make_teas(rows):
    """Build mock tea data from (id, name, category) tuples."""
    return pd.DataFrame(rows, columns=["id", NAME_COLUMN, "category"])


def test_normalize_names_removes_accents_case_and_extra_spaces():
    names = pd.Series(["  Xī Hú  Lóngjǐng ", "TIEGUANYIN"])
    assert normalize_names(names).tolist() == ["xi hu longjing", "tieguanyin"]


def test_normalize_names_handles_apostrophes_and_other_punctuation():
    # Apostrophes vanish with no space; hyphens and commas become a space
    names = pd.Series(["Pu'er", "Pu`er", "Da-Hong-Pao", "Bai Hao, Yinzhen"])
    assert normalize_names(names).tolist() == [
        "puer", "puer", "da hong pao", "bai hao yinzhen"
    ]


def test_normalize_names_keeps_the_index():
    names = pd.Series(["Sencha", "Matcha"], index=[10, 42])
    assert normalize_names(names).index.tolist() == [10, 42]


def test_normalize_names_empty_series():
    # Edge case: no names at all
    result = normalize_names(pd.Series([], dtype=object))
    assert result.empty


def test_normalize_names_rejects_a_plain_list():
    # Error: the function needs a pandas Series, not a list
    with pytest.raises(AttributeError):
        normalize_names(["Sencha", "Matcha"])
