
# 📊 SALES FORECASTING PROJECT

# 1. IMPORT LIBRARIES
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

# 2. LOAD DATASET
df = pd.read_csv(r"C:\Users\Varshini\OneDrive\Desktop\ML Task1\superstore.csv", encoding='latin1')

print("First 5 rows:")
print(df.head())

# 3. DATA PREPROCESSING

# Convert to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Sort by date
df = df.sort_values('Order Date')

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 4. CREATE TIME SERIES DATA

# Group by date
daily_sales = df.groupby('Order Date')['Sales'].sum().reset_index()

print("\nDaily Sales Data:")
print(daily_sales.head())

# 5. FEATURE ENGINEERING

daily_sales['Year'] = daily_sales['Order Date'].dt.year
daily_sales['Month'] = daily_sales['Order Date'].dt.month
daily_sales['Day'] = daily_sales['Order Date'].dt.day

# 6. TRAIN-TEST SPLIT


X = daily_sales[['Year', 'Month', 'Day']]
y = daily_sales['Sales']

split = int(len(daily_sales) * 0.8)

X_train, X_test = X[:split], X[split:]
y_train, y_test = y[:split], y[split:]


# 7. TRAIN MODEL


model = LinearRegression()
model.fit(X_train, y_train)

# 8. PREDICTIONS


y_pred = model.predict(X_test)

# 9. MODEL EVALUATION
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print("\nModel Performance:")
print("MAE:", mae)
print("RMSE:", rmse)


# 10. VISUALIZATION


# Actual vs Predicted
plt.figure(figsize=(12,5))

plt.plot(daily_sales['Order Date'][split:], y_test, label='Actual')
plt.plot(daily_sales['Order Date'][split:], y_pred, label='Predicted')

plt.legend()
plt.title("Actual vs Predicted Sales")
plt.xlabel("Date")
plt.ylabel("Sales")

plt.show()

# Full Trend
plt.figure(figsize=(12,5))

plt.plot(daily_sales['Order Date'], daily_sales['Sales'])

plt.title("Overall Sales Trend")
plt.xlabel("Date")
plt.ylabel("Sales")

plt.show()


# 11. FUTURE PREDICTION
future_data = pd.DataFrame({
    'Year': [2026],
    'Month': [12],
    'Day': [25]
})

future_prediction = model.predict(future_data)

print("\nFuture Prediction:")
print("Predicted Sales:", future_prediction[0])

