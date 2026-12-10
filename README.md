
# Smart-Cart-Multi-Source-Payment

This repository contains the source code, datasets, and generated results for the paper:

*"An Integrated Framework for Smart Shopping Cart Management, Budget Control, and Multi-Source Automatic Settlement"*
Author: Mohammad Nabavi Tabatabaei

## 📌 Project Overview
This project provides an engineering approach to harmonize a smart shopping cart, the customer's desired budget, and the allowable payment capacity. It includes data preprocessing, a recommendation engine based on co-occurrence, and a financial simulation engine for multi-source payment allocation with constraint control.

## 📂 Repository Structure
   Prepare_data.py: Cleans the raw Groceries dataset and generates synthetic financial variables (budget, account limits) using a fixed random seed (1405) for reproducibility.
   *recommendation.py: Implements and evaluates the co-occurrence recommendation algorithm against a baseline frequency method.
   *simulation.py: Simulates the multi-source allocation engine and validates security constraints (e.g., preventing withdrawals exceeding limits).
   *charts.py & more_charts.py: Python scripts used to generate the statistical charts (Accuracy, Financial Allocation Status, CDF) presented in the paper.
   *data.csv: The raw "Groceries" dataset used for real transaction data.
   *table_2_data.csv & all_records_data.csv: Processed datasets containing the mapped synthetic financial attributes.
   *test_table.ipynb: A Jupyter Notebook for interactive visualization of the dataset tables.
   *output_*.html*: Formatted HTML reports of the execution outputs for easy reading.

## ⚙️ Requirements
To run this project, you need Python 3.x and the following libraries. You can install them using pip:
```bash
pip install pandas numpy matplotlib scikit-learn
