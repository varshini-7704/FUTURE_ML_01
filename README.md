# 📊 Sales Forecasting using Machine Learning

## 📌 Project Overview

This project focuses on building a **Sales Forecasting System** using Machine Learning techniques. The goal is to predict future sales based on historical retail data and present insights in a clear and business-friendly manner.

Sales forecasting plays a crucial role in helping businesses make informed decisions related to inventory management, financial planning, and resource allocation.

---

## 🎯 Objectives

* Predict future sales using historical data
* Analyze sales trends and patterns over time
* Build a machine learning model for forecasting
* Visualize results for better business understanding

---

## 📂 Dataset Description

The dataset used in this project is a **Superstore retail dataset**, which includes:

* Order Date
* Sales
* Profit
* Quantity
* Category and Sub-Category
* Region, State, and City

This dataset represents real-world business transactions.

---

## ⚙️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib

---

## 🧹 Data Preprocessing

* Checked for missing values
* Converted `Order Date` to datetime format
* Sorted data based on date

---

## 🔄 Time-Series Transformation

The transactional data was converted into time-series format by:

* Grouping sales data by `Order Date`
* Calculating daily total sales

---

## 🛠️ Feature Engineering

Extracted time-based features:

* Year
* Month
* Day

These features help the model understand temporal patterns.

---

## 🤖 Model Building

A **Linear Regression** model was used to forecast future sales.

* Simple and effective for trend analysis
* Helps in understanding overall data behavior

---

## 📊 Model Evaluation

The model performance was evaluated using:

* **MAE (Mean Absolute Error)** → Measures average prediction error
* **RMSE (Root Mean Square Error)** → Penalizes larger errors

---

## 📈 Results & Insights

* Sales data shows high fluctuations over time
* The model captures the overall trend but not sudden spikes
* Predictions are smooth compared to actual data

---

## 📌 Visualizations

* Sales Trend Graph
* Actual vs Predicted Sales Graph

These visualizations help in understanding business patterns easily.

---

## 🧠 Conclusion

This project demonstrates how machine learning can be applied to real-world business problems like sales forecasting. The model provides useful insights for decision-making, although more advanced models can improve accuracy.

---

## 🚀 Future Improvements

* Use advanced models like Random Forest or ARIMA
* Improve accuracy by capturing seasonality
* Build interactive dashboards using Power BI or Tableau

---

## 📎 How to Run

1. Install required libraries:

```
pip install pandas numpy matplotlib scikit-learn
```

2. Run the Python script:

```
python main.py
```

3. Ensure dataset file is placed correctly.

---

## ⭐ Acknowledgment

This project was developed as part of a Machine Learning learning task to understand real-world applications of forecasting.

---

## 👩‍💻 Author

**Bonu Sai Durga Veera Deva Varshini**
Fututre intern - Machine  Learning
