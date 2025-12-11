Here is your **complete, clean, copy-paste-ready `README.md`** with **three image placeholders** exactly as you requested (Landing Page, Dashboard, Gemini Suggestion).

---

# 📦 Infosys SmartStock — AI-Driven Inventory Optimization

SmartStock is an AI-powered **Inventory Optimization System** designed for retail stores.
It predicts weekly sales, prevents stockouts, reduces overstocking, and generates **clear inventory recommendations** using **Google Gemini AI**.

This project blends **Machine Learning**, **Generative AI**, and a **Flask web app**, providing retailers with real-time insights for smarter inventory planning.

---

## 📌 Project Demo Images

(Add your actual image links in place of the placeholders)

### 🖼️ Landing Page

`![Landing Page](ADD_YOUR_IMAGE_LINK_HERE)`

### 📊 Input From user

`![Input fields](ADD_YOUR_IMAGE_LINK_HERE)`

### 📊 Dashboard (Prediction + Charts)

`![Dashboard](ADD_YOUR_IMAGE_LINK_HERE)`

### 🤖 Gemini AI Summary Section

`![Gemini Suggestion](ADD_YOUR_IMAGE_LINK_HERE)`

---

# 🚀 1. Introduction

## 1.1 Problem Statement

Retail stores struggle with two major issues:

* **Overstocking** → high storage cost & product wastage
* **Understocking** → stockouts, unhappy customers, revenue loss

SmartStock solves this by predicting **Weekly Sales** at the store-department level and generating:

* Safety Stock
* Reorder Point
* Stockout Risk
* Actionable AI recommendations

---

## 1.2 Objective

Build a **high-accuracy ML model** to forecast sales and convert predictions into business decisions through:

* Inventory insights
* Automated summaries using **Gemini 2.5 Flash**
* A Flask-based web application

SmartStock helps retail stores move from **reactive** to **proactive** inventory management.

---

# 📊 2. Dataset & Preprocessing

## 2.1 Dataset Used

Dataset: **Walmart Sales Forecasting (Kaggle)**
Files Used:

| File Name    | Shape       | Description                                           |
| ------------ | ----------- | ----------------------------------------------------- |
| train.csv    | (421570, 5) | Historical Weekly Sales                               |
| test.csv     | (115064, 4) | Prediction input                                      |
| stores.csv   | (45, 3)     | Store Type & Size                                     |
| features.csv | (8190, 12)  | Temperature, Fuel Price, CPI, Unemployment, MarkDowns |

---

## 2.2 Input & Output Variables

**Target Variable**

* `Weekly_Sales`

**Input Features**

* Store/Dept: Store, Dept, Type, Size
* Time-Based: Year, Month, Week, Day, IsWeekend, IsHoliday
* External Factors: CPI, Fuel Price, MarkDown1-5, Unemployment

---

## 2.3 Preprocessing Steps

| Step                       | Action                         | Reason                     |
| -------------------------- | ------------------------------ | -------------------------- |
| Missing Values (MarkDowns) | Fill with 0                    | No promotion assumed       |
| Missing CPI/Unemployment   | Interpolation                  | Smooth time series         |
| Feature Creation           | Extract Year, Month, Week, Day | Capture seasons & patterns |
| Data Merging               | Merge all files                | Form unified dataset       |
| One-Hot Encoding           | Convert Store Type             | ML compatibility           |

---

# 🤖 3. Modeling & Evaluation

Multiple regression models were tested.
Best performance achieved by **Random Forest Regressor**.

| Model             | R² Score   | Notes                             |
| ----------------- | ---------- | --------------------------------- |
| Linear Regression | 0.09       | Too weak for complex data         |
| Decision Tree     | 0.96       | Good but may overfit              |
| **Random Forest** | **0.9787** | ✔ Best accuracy, stable, reliable |

### ✅ Why Random Forest?

* Handles non-linearity very well
* Reduces overfitting
* Explains **97.87%** variance in weekly sales

---

# 💡 4. SmartStock System + Gemini Integration

SmartStock uses Flask + ML + Gemini to deliver full inventory automation.

---

## 4.1 Inventory Logic

1. **Predicted Sales** → Forecast by ML
2. **Safety Stock** = 10% buffer
3. **Required Stock** = Predicted Sales + Safety Stock
4. **Reorder Point (ROP)**

   ```
   ROP = (Daily Demand × Lead Time) + Safety Stock
   ```

---

## 4.2 Role of Gemini AI

Gemini converts raw ML output into **clean business insights** like:

* Expected sales trend
* Stockout risk
* Optimal reorder target
* Final action plan
* Critical/urgent alerts

It outputs **simple bullet-like lines** for easy understanding.

---

# 🧠 5. Conclusion & Future Scope

SmartStock successfully delivers:

* **97.87% accurate ML predictions**
* **Auto-generated AI recommendations**
* **An interactive prediction dashboard**

### 🚀 Future Enhancements

* Add EOQ (Economic Order Quantity)
* Integrate time-series models (Prophet, LSTM)
* Provide adjustable safety-stock settings
* Add user authentication and analytics logs

---

# 🛠️ Installation & Setup

### 1. Clone the Project

```bash
git clone <your-repo-link>
cd SmartStock
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Add Gemini API Key

Inside your code:

```python
genai.configure(api_key="YOUR_KEY")
```

### 4. Run Flask App

```bash
python app.py
```

Access the app at:
👉 [http://127.0.0.1:5000/](http://127.0.0.1:5000/)

---

# 📁 Project Structure

```
SmartStock/
│── app.py
│── weekly_sales_lib.py
│── templates/
│    ├── index.html
│    └── results.html
│── static/
│── models/
│── README.md
│── requirements.txt
```

---

# 🧑‍💻 Technologies Used

* Python
* Flask
* Random Forest Regressor
* Plotly Visualization
* Google Gemini 2.5 Flash
* Pandas, NumPy
* HTML/CSS (Bootstrap)

---

# 👨‍🎓 Author

**Abhishek Yaduwanshi**
MCA (5-Year)
IIPS, DAVV, Indore

---

If you want, I can also prepare:
✅ A beautiful project **presentation PPT**
✅ A polished **project report PDF**
✅ GitHub repository formatting

Just tell me!
