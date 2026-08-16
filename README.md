# Pandas Basic Operations

This program demonstrates some of the basic operations used in **Data Analytics with Python** using the **Pandas** and **NumPy** libraries.

The program covers creating Series and DataFrames, importing datasets, accessing data, filtering records, sorting data, and performing basic statistical operations.

---

## 📌 Topics Covered

* Pandas Series
* Pandas DataFrame
* Creating a DataFrame from a dictionary
* Checking the shape of a dataset
* Accessing DataFrame indexes and columns
* Importing CSV files
* Importing Excel files
* Viewing the first and last records
* Checking dataset information
* Selecting specific columns
* Selecting rows using `iloc`
* Selecting rows using `loc`
* Filtering data using conditions
* Sorting DataFrame values
* Generating descriptive statistics
* Calculating sum
* Calculating mean

---

## 🛠️ Libraries Used

```python
import pandas as pd
import numpy as np
```

### Pandas

Pandas is used for creating and manipulating Series and DataFrames and for working with datasets.

### NumPy

NumPy is imported for numerical and data analysis operations.

---

# 1. Creating a Pandas Series

A Pandas Series is a one-dimensional labeled data structure.

The program creates a Series containing quarterly sales targets:

```python
sales_target = pd.Series(
    [15000, 18000, 12000, 22000],
    index=['Q1', 'Q2', 'Q3', 'Q4']
)
```

The index labels represent the four quarters.

### Output concept

| Quarter | Sales Target |
| ------- | -----------: |
| Q1      |        15000 |
| Q2      |        18000 |
| Q3      |        12000 |
| Q4      |        22000 |

---

# 2. Creating a Pandas DataFrame

A dictionary containing store information is converted into a DataFrame.

The dataset contains:

* Store ID
* Region
* Revenue

```python
store_df = pd.DataFrame(store_data)
```

A DataFrame is a two-dimensional table consisting of rows and columns.

---

## Checking the Shape

```python
print(store_df.shape)
```

The `shape` attribute returns:

```text
(number of rows, number of columns)
```

---

## Accessing Index

```python
print(store_df.index)
```

The `index` attribute displays the row labels of the DataFrame.

---

## Accessing Columns

```python
print(store_df.columns)
```

The `columns` attribute displays the column names.

---

# 3. Importing CSV and Excel Files

Pandas can be used to import datasets from different file formats.

### Importing a CSV file

```python
df_csv = pd.read_csv("monthly_sales.csv", index_col="Transaction_ID")
```

The `read_csv()` function is used to load a CSV file into a DataFrame.

The `index_col` parameter specifies the column that should be used as the DataFrame index.

### Importing an Excel file

```python
df_excel = pd.read_excel(
    "employee_records.xlsx",
    sheet_name="2026_Staff"
)
```

The `read_excel()` function is used to import data from an Excel file.

The `sheet_name` parameter specifies which worksheet should be imported.

---

# 4. Inspecting a Dataset

The program uses several functions to understand the imported dataset.

## First Records

```python
print(df_csv.head())
```

`head()` displays the first five rows by default.

---

## Last Records

```python
print(df_csv.tail(3))
```

`tail(3)` displays the last three rows.

---

## Dataset Information

```python
print(df_csv.info())
```

`info()` provides information such as:

* Number of entries
* Column names
* Number of non-null values
* Data types
* Memory usage

---

# 5. Selecting Columns

Specific columns can be selected from a DataFrame.

For example:

```python
df_orders[['Customer_Segment', 'Order_Value']]
```

This returns only the selected columns from the dataset.

Selecting specific columns is useful when only certain variables are required for analysis.

---

# 6. Selecting Rows Using `iloc`

The `iloc` method is used for **integer-position-based indexing**.

Example:

```python
df_orders.iloc[10, 3]
```

This accesses the value located at:

* Row position: `10`
* Column position: `3`

`iloc` works based on numerical positions rather than column labels.

---

# 7. Selecting Rows Using `loc`

The `loc` method is used for **label-based indexing**.

It can also be used with conditions to select specific records.

For example, the program selects orders based on conditions involving `Order_ID`, `Order_Value`, and `Discount_Applied`.

`loc` is useful when we want to work with actual row/column labels or conditional selections.

---

# 8. Filtering Data

The program filters orders using multiple conditions.

For example:

```python
filtered_orders = df_orders[
    (df_orders['Order_Value'] > 500) &
    (df_orders['Discount_Applied'] == True)
]
```

This selects orders where:

* `Order_Value` is greater than 500
* `Discount_Applied` is `True`

The `&` operator is used to combine multiple conditions.

---

# 9. Sorting Data

The inventory dataset is sorted using `sort_values()`.

### Sorting by Stock Quantity

```python
df_inventory.sort_values(
    'Stock_Quantity',
    ascending=False
)
```

This sorts the dataset from the highest stock quantity to the lowest.

### Sorting by Multiple Columns

```python
df_inventory.sort_values(
    ['Product_Category', 'Unit_Price'],
    ascending=[True, False]
)
```

This sorts the data:

1. By `Product_Category` in ascending order
2. By `Unit_Price` in descending order

---

# 10. Descriptive Statistics

The `describe()` function provides statistical information about numerical columns.

```python
print(df_inventory.describe())
```

It can provide values such as:

* Count
* Mean
* Standard deviation
* Minimum
* 25th percentile
* Median
* 75th percentile
* Maximum

This is useful for getting a quick statistical overview of a dataset.

---

# 11. Calculating Total Stock

The program calculates the total stock quantity using:

```python
total_stock = df_inventory['Stock_Quantity'].sum()
```

The `sum()` function adds all values in the selected column.

---

# 12. Calculating Average Price

The average unit price is calculated using:

```python
average_price = df_inventory['Unit_Price'].mean()
```

The `mean()` function calculates the arithmetic average of the values.

---

# 📂 Files Used

The program works with the following datasets:

```text
monthly_sales.csv
employee_records.xlsx
df_orders.csv
df_inventory.csv
```

Make sure these files are available in the correct project directory before running the program.

---

# ▶️ How to Run

### 1. Install Pandas

```bash
pip install pandas
```

### 2. Install NumPy

```bash
pip install numpy
```

For Excel files, you may also need:

```bash
pip install openpyxl
```

### 3. Run the Python program

```bash
python xlcsvbasicoperations.py
```

---

# 🎯 Learning Objectives

After completing this program, you should be able to:

* Create and work with Pandas Series
* Create DataFrames
* Import CSV and Excel datasets
* Inspect datasets
* Select rows and columns
* Understand `iloc` and `loc`
* Filter data using conditions
* Sort datasets
* Generate descriptive statistics
* Perform basic numerical calculations on datasets

---

## 📚 Concepts Demonstrated

| Operation                | Pandas Function / Attribute |
| ------------------------ | --------------------------- |
| Create Series            | `pd.Series()`               |
| Create DataFrame         | `pd.DataFrame()`            |
| Dataset shape            | `.shape`                    |
| Dataset index            | `.index`                    |
| Dataset columns          | `.columns`                  |
| Read CSV                 | `pd.read_csv()`             |
| Read Excel               | `pd.read_excel()`           |
| First rows               | `.head()`                   |
| Last rows                | `.tail()`                   |
| Dataset information      | `.info()`                   |
| Position-based selection | `.iloc[]`                   |
| Label-based selection    | `.loc[]`                    |
| Filtering                | Boolean conditions          |
| Sorting                  | `.sort_values()`            |
| Statistics               | `.describe()`               |
| Total                    | `.sum()`                    |
| Average                  | `.mean()`                   |

---

## 👨‍💻 Purpose

This program is created for **learning and practicing basic Data Analytics operations using Python and Pandas**.

It serves as a beginner-level reference for commonly used Pandas operations before moving on to more advanced topics such as data cleaning, visualization, grouping, aggregation, and exploratory data analysis.
