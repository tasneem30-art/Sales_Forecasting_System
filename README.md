# 📈 Intelligent Sales Forecasting System

## 📌 Project Overview

This project is an AI and Machine Learning based Sales Forecasting System developed using Python. It analyzes historical retail sales data, predicts future sales, detects unusual sales patterns, segments products based on demand, and displays the results through an interactive Streamlit dashboard.

The project uses multiple forecasting techniques and compares their performance to select the best model for production use.

---

## 🎯 Objectives

- Analyze historical sales data
- Forecast future product demand
- Detect unusual sales spikes and drops
- Segment products based on demand patterns
- Build an interactive dashboard for business users

---

## 📂 Dataset

### Primary Dataset
- Superstore Sales Dataset (Kaggle)
- File Used: `train.csv`

### Secondary Dataset
- Video Game Sales Dataset (Used for anomaly detection practice)

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- XGBoost
- Statsmodels
- Prophet
- Streamlit

---

## 📋 Project Tasks

### Task 1 – Data Preprocessing & Exploration

- Loaded and cleaned the dataset
- Converted date columns
- Created Year, Month, Quarter and Season features
- Performed exploratory data analysis
- Aggregated daily sales into weekly and monthly sales

---

### Task 2 – Time Series Analysis

- Monthly sales trend analysis
- Time Series Decomposition
- ADF Stationarity Test
- Trend and Seasonality Analysis

---

### Task 3 – Sales Forecasting

Three forecasting models were developed:

- SARIMA
- Facebook Prophet
- XGBoost

Performance was compared using:

- MAE
- RMSE
- MAPE

The best-performing model was selected for deployment.

---

### Task 4 – Category & Region Forecasting

Forecasts were generated for:

- Furniture
- Technology
- Office Supplies
- West Region
- East Region

---

### Task 5 – Anomaly Detection

Two anomaly detection methods were used:

- Isolation Forest
- Z-Score Method

Sales spikes and unusual sales drops were identified.

---

### Task 6 – Product Demand Segmentation

Products were grouped using K-Means Clustering.

Demand groups include:

- High Volume, Stable Demand
- Low Volume, High Volatility
- Growing Demand
- Declining Demand

---

### Task 7 – Streamlit Dashboard

The dashboard contains four pages:

### 📊 Sales Overview
- Total Sales by Year
- Monthly Sales Trend
- Region Filter
- Category Filter

### 📈 Forecast Explorer
- Forecast Results
- Model Performance
- Forecast Horizon

### 🚨 Anomaly Report
- Detected Anomalies
- Anomaly Chart

### 📦 Demand Segments
- Cluster Visualization
- Product Demand Groups

---

## 📁 Project Structure

```
Sales Forecast System/
│
├── app.py
├── train.csv
├── comparison.csv
├── forecast.csv
├── anomalies.csv
├── clusters.csv
├── xgb_model.pkl
├── requirements.txt
└── README.md
```

---

## ▶️ How to Run

### Install the required libraries

```
pip install -r requirements.txt
```

### Run the Streamlit app

```
streamlit run app.py
```

---

## 📊 Best Performing Model

After comparing all three forecasting models:

- SARIMA
- Prophet
- XGBoost

**XGBoost** achieved the lowest forecasting error (MAE, RMSE and MAPE), making it the recommended model for deployment.

---

## 📌 Future Improvements

- Live sales database integration
- Automatic model retraining
- Longer forecasting horizon
- Cloud deployment
- Real-time inventory recommendations

---

## 👨‍💻 Developed By

**Tasneem Ansari**

AI & Machine Learning Mini Project
