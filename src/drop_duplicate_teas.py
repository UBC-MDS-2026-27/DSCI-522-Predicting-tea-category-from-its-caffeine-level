import click

# English tea name, used only to find duplicate teas. It is dropped before the split.
# Change this if the column has a different name in the raw data.
NAME_COLUMN = "name_en"

# Helper function to help with finding duplicate teas
def normalize_names(names):
    """
    Turn tea names into keys that are the same for different spellings.

    Each key is lowercase, has no diacritics (e.g. ``"ǔ"`` -> ``"u"``), has no
    punctuation, and has single spaces between words. Apostrophes are removed
    without a space, so ``"Pu'er"`` and ``"Puer"`` give the same key; other
    punctuation becomes a space, so ``"Da-Hong-Pao"`` and ``"Da Hong Pao"`` do too.

    Parameters
    ----------
    names : pandas.Series
        Tea names in English.

    Returns
    -------
    pandas.Series
        The normalized name keys, with the same index as ``names``.

    Examples
    --------
    >>> normalize_names(pd.Series(["  Xī Hú  Lóngjǐng ", "Pu'er"])).tolist()
    ['xi hu longjing', 'puer']
    """
    return (
        names.astype(str)
        # Split letters from their accents ("ǐ" -> "i" + accent)...
        .str.normalize("NFKD")
        # ...then drop the accents, which are the only non-ASCII characters left
        .str.encode("ascii", errors="ignore")
        .str.decode("ascii")
        .str.lower()
        .str.replace(r"['`]", "", regex=True)
        .str.replace(r"[^a-z0-9\s]", " ", regex=True)
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
    )

def drop_duplicate_teas(data):
    """
    Find teas listed more than once, warn about them and keep the first listing.

    Two rows are the same tea when their names give the same key from
    ``normalize_names``. Every row in a duplicate group is printed in the
    warning, so the duplicates can be checked by hand.

    Parameters
    ----------
    data : pandas.DataFrame
        Data containing ``NAME_COLUMN``.

    Returns
    -------
    pandas.DataFrame
        The data with only the first row of each duplicate group kept.

    Raises
    ------
    click.ClickException
        If two listings of the same tea have different tea categories,
        because then it isn't clear which label is right.
    """
    name_key = normalize_names(data[NAME_COLUMN])
    is_duplicate = name_key.duplicated(keep=False)
    if not is_duplicate.any():
        return data

    duplicates = data[is_duplicate].assign(name_key=name_key[is_duplicate]).sort_values("name_key")

    # The same tea can't belong to two categories
    conflicting = duplicates.groupby("name_key")["category"].nunique()
    conflicting = conflicting[conflicting > 1]
    if not conflicting.empty:
        raise click.ClickException(
            "These teas are listed more than once with different tea categories:\n"
            + duplicates.loc[
                duplicates["name_key"].isin(conflicting.index), ["id", NAME_COLUMN, "category"]
            ].to_string(index=False)
        )

    n_dropped = int(name_key.duplicated(keep="first").sum())
    click.secho(
        f"Warning: {n_dropped} duplicate teas found and removed "
        f"({duplicates['name_key'].nunique()} teas were listed more than once). "
        "The first listing of each tea is kept:\n"
        f"{duplicates[['id', NAME_COLUMN, 'category']].to_string(index=False)}",
        fg="yellow",
        err=True,
    )
    return data[~name_key.duplicated(keep="first")]