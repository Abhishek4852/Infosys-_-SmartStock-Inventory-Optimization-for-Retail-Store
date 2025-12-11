# weekly_sales_lib.py

import pandas as pd
import joblib
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta

# Load trained model and feature columns
model = joblib.load('random_forest_model.pkl')
feature_columns = joblib.load('feature_columns.pkl')

def predict_future_sales():
    """
    Function to predict weekly sales for a store/department/item for next week, month, or 3 months
    """
    print("Welcome to Weekly Sales Prediction!")
    
    # User inputs
    store = int(input("Enter Store number: "))
    dept = int(input("Enter Department number: "))
    size = int(input("Enter Store Size: "))
    type_ = input("Enter Store Type (A/B/C): ").upper()
    
    period = input("Prediction period? (week/month/3months): ").lower()
    
    today = datetime.today()
    
    if period == 'week':
        dates_to_predict = [today + timedelta(weeks=1)]
    elif period == 'month':
        dates_to_predict = [today + relativedelta(months=1)]
    elif period == '3months':
        dates_to_predict = [today + relativedelta(months=i) for i in range(1, 4)]
    else:
        print("Invalid period! Using next week by default.")
        dates_to_predict = [today + timedelta(weeks=1)]
    
    predictions = []
    
    for pred_date in dates_to_predict:
        df = pd.DataFrame([{
            'Store': store,
            'Dept': dept,
            'Size': size,
            'Type': type_,
            'Year': pred_date.year,
            'Month': pred_date.month,
            'Week': pred_date.isocalendar()[1],
            'Day': pred_date.day,
            'IsWeekend': int(pred_date.weekday() >= 5),
            'IsHoliday': 0  # assume no holiday, user can modify later
        }])
        
        # Convert categorical to dummy
        df = pd.get_dummies(df, drop_first=True)
        
        # Align features with training set
        df = df.reindex(columns=feature_columns, fill_value=0)
        
        # Predict
        pred = model.predict(df)[0]
        predictions.append((pred_date.strftime("%Y-%m-%d"), round(pred, 2)))
    
    print("\nPredictions:")
    for date_str, value in predictions:
        print(f"{date_str}: {value}")

# Direct call example
if __name__ == "__main__":
    predict_future_sales()
