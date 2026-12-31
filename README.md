# Sales Prediction using Python

## Project Overview
This project focuses on predicting product sales based on advertising expenditure across three different media channels: TV, Radio, and Newspaper.

A Linear Regression model is developed to understand the relationship between advertising budgets and sales, followed by a Streamlit web application for interactive sales prediction.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Pickle

## Project Workflow
1. Data loading and preprocessing
2. Exploratory Data Analysis (EDA)
3. Correlation heatmap and visualization
4. Training a Linear Regression model
5. Model evaluation using MAE and MSE
6. Actual vs. Predicted Sales visualization
7. Prediction using new advertising budgets
8. Saving the trained model using Pickle
9. Deploying an interactive Streamlit application

## Dataset
The dataset contains advertising expenditure for:
- TV
- Radio
- Newspaper

The target variable is Sales.

## Files Included
- `sales_prediction.ipynb` – Main project notebook containing data analysis, visualizations, model training, and evaluation.
- `Advertising.csv` – Dataset used for the project.
- `model.pkl` – Saved trained Linear Regression model.
- `app.py` – Streamlit application for sales prediction.

## Model Evaluation
The model was evaluated using:
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)

## Application
The Streamlit application allows users to enter advertising budgets for TV, Radio, and Newspaper and obtain predicted sales.

## Internship
CodeAlpha Data Science Internship – Task 4
