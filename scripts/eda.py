"""
Read in training data and perform exploratory analysis. 

Generate table with summary statistics for each tea category and a figure showing frequency of each tea 
category by caffeine class. Save table to csv file and figure to png file.
 """
 
from pathlib import Path

import click
import os
import sys

import pandas as pd

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.eda_summary import summary_table
from src.eda_figure import distribution_plot

@click.command()
@click.option(
    "--train-data",
    type=click.Path(exists=True, dir_okay=False),
    required=True,
    help="Path to the training data (.csv).",
)
@click.option(
    "--write-table-to",
    type=click.Path(file_okay=False),
    required=True,
    help="Folder to save the table in (created if it doesn't exist).",
)
@click.option(
    "--write-figure-to",
    type=click.Path(file_okay=False),
    required=True,
    help="Folder to save the figure in (created if it doesn't exist).",
)

def main(train_data, write_table_to, write_figure_to):
    """
    Perform exploratory analysis of caffeine level and tea category. Save tables and figures.

    Parameters
    ----------
    train_data : str
        URL of the CSV file to import training data.
    write_table_to : str
        Folder to save the table in, e.g. ``results/tables``. Created if it
        does not exist. The file keeps the name from the end of the URL.
    write_figure_to : str
        Folder to save the figures in, e.g. ``results/figures``. Created if it
        does not exist. The file keeps the name from the end of the URL.

    Returns
    -------
    None
        The table and figures are generated and saved to the ``write_to`` folder.

    Examples
    --------
    From the command line:

    $ python scripts/eda.py --train-data data/processed/tea_train.csv --write-table-to results/tables --write-figure-to results/figures
    """
    tea_train = pd.read_csv(train_data)

    # summary, table 1
    table = summary_table(tea_train)

    write_table_to = Path(write_table_to)
    write_table_to.mkdir(parents=True, exist_ok=True)
    table.to_csv(write_table_to / "eda_summary_table.csv", index=False)

    # distribution plot, figure 1
    chart = distribution_plot(tea_train)

    write_figure_to = Path(write_figure_to)
    os.makedirs(write_figure_to, exist_ok=True)
    chart.save(os.path.join(write_figure_to, "caffeine_by_tea_category.png"), scale_factor=2)


if __name__ == "__main__":
    main()
