# weekly_sales_recommendation.py

import pandas as pd
import numpy as np
import joblib
from datetime import timedelta

# Load trained model & feature columns
model = joblib.load('random_forest_model.pkl')
feature_columns = joblib.load('feature_columns.pkl')

def recommend_future_sales():
    print("Welcome to Weekly Sales & Inventory Recommendation System!")

    # 1️⃣ User Inputs
    store = int(input("Enter Store number: "))
    dept = int(input("Enter Department number: "))
    size = int(input("Enter Store Size: "))
    store_type = input("Enter Store Type (A/B/C): ").upper()
    period = input("Prediction period? (week/month/3months): ").lower()
    current_stock = float(input("Enter Current Stock of this item: "))

    # Take Lead Time **once**
    while True:
        lead_time_input = input("Enter Lead Time in Days for this item: ")
        if lead_time_input.strip() == "":
            print("Please enter a valid number!")
            continue
        try:
            lead_time_days = int(lead_time_input)
            break
        except ValueError:
            print("Please enter a valid integer for Lead Time.")

    # Determine number of weeks to predict
    if period == 'week':
        weeks_to_predict = 1
    elif period == 'month':
        weeks_to_predict = 4
    elif period == '3months':
        weeks_to_predict = 12
    else:
        print("Invalid period, defaulting to 1 week")
        weeks_to_predict = 1

    # 2️⃣ Generate future dates (weekly)
    today = pd.to_datetime('today').normalize()
    future_dates = [today + timedelta(weeks=i) for i in range(1, weeks_to_predict + 1)]

    predictions = []

    for pred_date in future_dates:
        # Prepare dataframe for prediction
        df = pd.DataFrame({
            'Store': [store],
            'Dept': [dept],
            'Size': [size],
            'Type': [store_type],
            'Year': [pred_date.year],
            'Month': [pred_date.month],
            'Week': [pred_date.isocalendar()[1]],
            'Day': [pred_date.day],
            'IsWeekend': [int(pred_date.weekday() >= 5)]
        })

        # One-hot encoding for Type
        df = pd.get_dummies(df)

        # Align with training feature columns
        for col in feature_columns:
            if col not in df.columns:
                df[col] = 0
        df = df[feature_columns]

        # Predict future sales
        pred_sales = model.predict(df)[0]

        # 3️⃣ Inventory Recommendations
        safety_stock = 0.1 * pred_sales
        required_stock = pred_sales + safety_stock

        if current_stock > required_stock:
            stock_status = "Overstock"
        elif current_stock < required_stock:
            stock_status = "Understock"
        else:
            stock_status = "Stock OK"

        # Out-of-stock risk
        oos_risk = "Yes" if current_stock < pred_sales else "No"

        # Reorder point suggestion using single lead_time_days
        daily_demand = pred_sales / 7  # approximate daily demand
        reorder_point = lead_time_days * daily_demand

        predictions.append({
            'Date': pred_date.strftime("%Y-%m-%d"),
            'Predicted_Sales': round(pred_sales, 2),
            'Stock_Status': stock_status,
            'Out_of_Stock_Risk': oos_risk,
            'Reorder_Point': round(reorder_point, 2)
        })

    # 4️⃣ Display results
    print("\n--- Future Sales & Inventory Recommendations ---")
    for item in predictions:
        print(f"Date: {item['Date']}")
        print(f"Predicted Sales: {item['Predicted_Sales']}")
        print(f"Stock Status: {item['Stock_Status']}")
        print(f"Out-of-Stock Risk: {item['Out_of_Stock_Risk']}")
        print(f"Reorder Point: {item['Reorder_Point']}")
        print("-" * 40)  # separator line for readability

# Direct call when file is run
if __name__ == "__main__":
    recommend_future_sales()
