import altair as alt

def distribution_plot(tea_data):
    """
    Bivariate distribution plot (circle chart) of frequency of caffeine level and tea category.
    
    Parameters
    ----------
    tea_data : str
        dataframe containing processed training data from the Chinese tea dataset

    Returns
    -------
    chart : altair plot object
        bubble chart of frequency of tea category by caffeine level

    Examples
    --------
    distribution_plot(tea_train)

    """
    required_columns = {"category", "caffeine_level"}
    missing_columns = required_columns - set(tea_data.columns)

    if missing_columns:
        raise KeyError(f"Missing required columns: {missing_columns}")


    caffeine_level_order = ["low", "moderate", "high"]
    chart = (
        alt.Chart(tea_data, width = 120, height = 200)
        .mark_circle()
        .encode(
            x=alt.X(
                "caffeine_level:N",
                title="Caffeine Level",
                sort=caffeine_level_order,
                axis=alt.Axis(labelAngle=0),
            ),
            y=alt.Y("category:N", title="Tea Category"),
            size=alt.Size(
                "count():Q",
                title="Number of Teas",
                scale=alt.Scale(range=[50, 500]),
            ),
            color=alt.Color("category:N", legend=None),
        )
        .properties(
            title="Tea Category Distribution by Caffeine Level",
        )
    )
    return chart