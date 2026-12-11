
def summary_table(tea_data):
    """
    Summary statistics by tea category for caffeine level, tea body, and oxidation level.
    
    Parameters
    ----------
    tea_data : str
        dataframe containing processed training data from the Chinese tea dataset

    Returns
    -------
    summary_table : pandas dataframe
        summary table with 5 columns

    Examples
    --------
    summary_table(tea_train)

    """
    table = (
            tea_data.groupby("category", as_index=False)
                .agg(
                    count=("category", "size"),
                    most_frequent_caffeine=("caffeine_level", lambda x: x.mode().iloc[0]),
                    most_frequent_body=("body", lambda x: x.mode().iloc[0]),
                    mean_oxidation=("oxidation_level", "mean"),
                )
                .round({"mean_oxidation": 3})
        )
    return table