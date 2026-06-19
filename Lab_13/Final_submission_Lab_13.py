import marimo

__generated_with = "0.23.8"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import numpy as np

    return mo, pd


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Tasks for Lab 13
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### **Task 1: Load the Superstore dataset into Python**
    """)
    return


@app.cell
def _(pd):
    df_superstore = pd.read_csv(r"A:\Data_Analytics_2.0\New Labs\Lab_13\Datasets\Superstore.csv", encoding= 'windows-1252')
    return (df_superstore,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Task 2 Display total rows, total columns, and column names.
    """)
    return


@app.cell
def _(df_superstore):
    df_superstore.shape
    return


@app.cell
def _(df_superstore):
    df_superstore.info()
    df_superstore
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ###Task 3: Calculate total sales revenue.
    """)
    return


@app.cell
def _(df_superstore):
    df_superstore['Sales'].sum()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Task 4: Find average profit per category.
    """)
    return


@app.cell
def _(df_superstore):
    df_superstore.groupby('Category')['Profit'].mean()
    return


@app.cell
def _(df_superstore):
    df_superstore.groupby('Category')['Quantity'].sum()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ###
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ###  Task 5: Group data by Region and calculate Total Sales and Average Profit.
    """)
    return


@app.cell
def _(df_superstore):
    df_regional_perform = df_superstore.groupby('Region')[['Sales', 'Profit']].agg(['sum', 'mean'])
    df_regional_perform
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Task 6: Find the top 5 customers by total purchase amount.
    """)
    return


@app.cell
def _(df_superstore):
    top_5_buyers = df_superstore.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head(5)
    top_5_buyers
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Task 7: Aggregate sales by Year (extract year from Order Date).
    """)
    return


@app.cell
def _(df_superstore, pd):
    # Step 1 Converting the Date columns into actulal date data
    df_superstore['Order Date'] = pd.to_datetime(df_superstore['Order Date'])
    # Step 2 Extracting the data
    df_superstore['Order_year'] = df_superstore['Order Date'].dt.year
    # Step 3 Aggregating the sales by Year
    df_sales_yearly = df_superstore.groupby('Order_year')['Sales'].sum()
    df_sales_yearly
    return


@app.cell
def _(df_superstore):
    # I want to see Top buyer for each hear: 
    yearly_cutomer_sales = df_superstore.groupby(['Order_year', 'Customer Name'])['Sales'].sum().reset_index()
    sorted_sales = yearly_cutomer_sales.sort_values(by='Sales', ascending=False)
    df_top_buyers_year = sorted_sales.groupby('Order_year').first()
    df_top_buyers_year
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Task 8: Merge Students Performance dataset and calculate average Math and Reading scores grouped by Gender
    """)
    return


@app.cell
def _(pd):
    df_students_dataset = pd.read_csv(r"A:\Data_Analytics_2.0\New Labs\Lab_13\Datasets\StudentsPerformance.csv", encoding= 'windows-1252')
    df_students_dataset
    return (df_students_dataset,)


@app.cell
def _(df_students_dataset):
    df_by_gender = df_students_dataset.groupby('gender')[['math score', 'reading score']].mean()
    df_by_gender
    return (df_by_gender,)


@app.cell
def _(df_by_gender):
    df_sorted = df_by_gender.sort_values(by=['math score', 'reading score'], ascending=False)
    df_sorted
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Task 9: Find number of Netflix titles per Type and Release Year.
    """)
    return


@app.cell
def _(pd):
    df_netflix = pd.read_csv(r"A:\Data_Analytics_2.0\New Labs\Lab_13\Datasets\netflix_titles.csv")
    df_netflix.shape
    return (df_netflix,)


@app.cell
def _(df_netflix):
    df_netflix.head()
    return


@app.cell
def _(df_netflix):
    df_netflix.groupby(['type', 'release_year']).size()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Task 10: Create Pivot Table: Rows → Category, Columns → Region, Values → Sales.
    """)
    return


@app.cell
def _(df_netflix):
    import mitosheet
    mitosheet.sheet(df_netflix)
    return


if __name__ == "__main__":
    app.run()
