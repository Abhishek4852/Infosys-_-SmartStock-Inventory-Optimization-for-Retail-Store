from flask import Flask, render_template, request
import pandas as pd
import plotly
import plotly.express as px
import json
import google.generativeai as genai
from weekly_sales_lib import model, feature_columns

# -----------------------------------------------------
# 🔹 Configure Gemini API
# -----------------------------------------------------
genai.configure(api_key="AIzaSyB4mjyenFY1yPRoeo318ugDz_G7xuXN9KA")

def generate_recommendation_summary(pred_df, inputs):
    """
    Generate AI-based summary using Gemini API (clean bullet-ready output)
    """
    prompt = f"""
You are an expert inventory planning assistant.
Rewrite the summary in **simple bullet lines only**.

📌 **RULES**
- NO stars (*, -, •)
- NO markdown headings (###)
- ONLY short bullet-like sentences, each on a new line
- Highlight critical/urgent points with words like [CRITICAL], [HIGH RISK], [URGENT]
- Do NOT use paragraphs
- Each point must be short, direct, and readable

📌 **Sections to Cover (as plain bullet lines)**
Expected Sales Trend
Stockout Risk
Safety Stock Need
Reorder Point Details
Final Action Plan

📌 Here is the data:
{pred_df.to_string(index=False)}

Store Details:
Store: {inputs['store']}
Department: {inputs['dept']}
Size: {inputs['size']}
Type: {inputs['store_type']}
Period: {inputs['period']}
Current Stock: {inputs['current_stock']}
Lead Time (Days): {inputs['lead_time']}

Provide ONLY clean bullet-like lines. Nothing else.
"""

    model_g = genai.GenerativeModel("models/gemini-2.5-flash")
    response = model_g.generate_content(prompt)
    return response.text


# -----------------------------------------------------
# 🔹 Flask App
# -----------------------------------------------------
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":

        # User Inputs
        store = int(request.form["store"])
        dept = int(request.form["dept"])
        size = int(request.form["size"])
        store_type = request.form["store_type"].upper()
        period = request.form["period"].lower()
        current_stock = float(request.form["current_stock"])
        lead_time_days = int(request.form["lead_time"])

        user_inputs = {
            "store": store,
            "dept": dept,
            "size": size,
            "store_type": store_type,
            "period": period,
            "current_stock": current_stock,
            "lead_time": lead_time_days
        }

        # -----------------------------------------------
        # Prediction Length
        # -----------------------------------------------
        today = pd.to_datetime("today").normalize()

        if period == "week":
            weeks_to_predict = 1
        elif period == "month":
            weeks_to_predict = 4
        else:
            weeks_to_predict = 12

        future_dates = [today + pd.Timedelta(weeks=i) for i in range(1, weeks_to_predict + 1)]
        predictions = []

        # -----------------------------------------------
        # Generate Predictions
        # -----------------------------------------------
        for pred_date in future_dates:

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

            df = pd.get_dummies(df)
            df = df.reindex(columns=feature_columns, fill_value=0)

            # ML prediction
            pred_sales = model.predict(df)[0]

            # Calculations
            safety_stock = pred_sales * 0.10
            required_stock = pred_sales + safety_stock

            stock_status = (
                "Overstock" if current_stock > required_stock else
                "Understock" if current_stock < required_stock else
                "Stock OK"
            )

            oos_risk = "Yes" if current_stock < pred_sales else "No"

            daily_demand = pred_sales / 7
            reorder_point = (daily_demand * lead_time_days) + safety_stock

            predictions.append({
                "Date": pred_date.strftime("%Y-%m-%d"),
                "Predicted_Sales": round(pred_sales, 2),
                "Stock_Status": stock_status,
                "Out_of_Stock_Risk": oos_risk,
                "Reorder_Point": round(reorder_point, 2)
            })

        df_pred = pd.DataFrame(predictions)

        # Charts
        fig_sales = px.line(df_pred, x="Date", y="Predicted_Sales", title="Predicted Sales Over Time")
        graphJSON_sales = json.dumps(fig_sales, cls=plotly.utils.PlotlyJSONEncoder)

        fig_stock = px.bar(df_pred, x="Date", y="Reorder_Point", title="Reorder Point Levels")
        graphJSON_stock = json.dumps(fig_stock, cls=plotly.utils.PlotlyJSONEncoder)

        # Gemini Summary
        ai_text = generate_recommendation_summary(df_pred, user_inputs)

        # Clean bullet lines
        summary_lines = [
            line.strip("-• ").strip()
            for line in ai_text.split("\n")
            if line.strip() not in ["", "---"]
        ]

        return render_template(
            "results.html",
            predictions=predictions,
            graphJSON_sales=graphJSON_sales,
            graphJSON_stock=graphJSON_stock,
            summary_lines=summary_lines
        )

    return render_template("index.html")


# -----------------------------------------------------
# Run App
# -----------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
