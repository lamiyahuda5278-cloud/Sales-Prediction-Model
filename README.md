# Sales Prediction Model

## Overview
This project predicts future sales using machine learning regression algorithms. It analyzes historical sales data, preprocesses the dataset, trains multiple regression models, and evaluates their performance.

## Features
- Data preprocessing
- Missing value handling
- Categorical feature encoding
- Feature scaling (if required)
- Model training
- Sales prediction
- Performance evaluation
- Data visualization

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

## Machine Learning Models
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

## Evaluation Metrics
- R² Score
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

## Project Structure
```
Sales-Prediction-Model/
│
├── dataset/
├── notebook.ipynb
├── sales_prediction.py
├── requirements.txt
├── README.md
└── images/
```

## Installation

```bash
git clone <repository-link>
cd Sales-Prediction-Model
pip install -r requirements.txt
```

## Usage

Run the project using:

```bash
python sales_prediction.py
```

or open the Jupyter notebook.

## Results

The trained model predicts future sales based on historical data. Performance is evaluated using R² Score, MAE, and RMSE. Graphs compare actual and predicted sales.
