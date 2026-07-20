from flask import Flask, render_template, request
import pandas as pd
import joblib
from pathlib import Path

# ==========================================
# Load Trained Pipeline
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "customer_churn_model.pkl"

model = joblib.load(MODEL_PATH)

app = Flask(__name__)


# ==========================================
# Home Page
# ==========================================

@app.route("/")
def home():
    return render_template("index.html")


# ==========================================
# Prediction
# ==========================================

@app.route("/predict", methods=["POST"])
def predict():

    try:

        data = {
            "gender": request.form["gender"],
            "SeniorCitizen": int(request.form["SeniorCitizen"]),
            "Partner": request.form["Partner"],
            "Dependents": request.form["Dependents"],
            "tenure": int(request.form["tenure"]),
            "PhoneService": request.form["PhoneService"],
            "MultipleLines": request.form["MultipleLines"],
            "InternetService": request.form["InternetService"],
            "OnlineSecurity": request.form["OnlineSecurity"],
            "OnlineBackup": request.form["OnlineBackup"],
            "DeviceProtection": request.form["DeviceProtection"],
            "TechSupport": request.form["TechSupport"],
            "StreamingTV": request.form["StreamingTV"],
            "StreamingMovies": request.form["StreamingMovies"],
            "Contract": request.form["Contract"],
            "PaperlessBilling": request.form["PaperlessBilling"],
            "PaymentMethod": request.form["PaymentMethod"],
            "MonthlyCharges": float(request.form["MonthlyCharges"]),
            "TotalCharges": float(request.form["TotalCharges"])
        }

        input_df = pd.DataFrame([data])

        prediction = model.predict(input_df)[0]

        probability = model.predict_proba(input_df)[0]

        churn_probability = probability[1] * 100

        if prediction == 1:
            result = "⚠️ Customer is likely to Churn"
        else:
            result = "✅ Customer is likely to Stay"

        if churn_probability >= 80:
            confidence = "High"

        elif churn_probability >= 60:
            confidence = "Medium"

        else:
            confidence = "Low"

        return render_template(
            "index.html",
            prediction=result,
            probability=round(churn_probability,2),
            confidence=confidence
        )

    except Exception as e:

        return render_template(
            "index.html",
            prediction=f"Error : {e}"
        )


# ==========================================
# Run App
# ==========================================

if __name__ == "__main__":
    app.run(debug=True)

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)