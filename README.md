# Customer Churn Prediction

## Problem

Telecom companies often lose customers when they leave for a competitor, and this loss can significantly affect revenue. The challenge was to identify customers who are at risk of churn early, so the business can take preventive action such as offering discounts, improving support, or personalizing retention efforts.

The main problem was that churn is not always obvious from customer records, and manual analysis is slow and unreliable. A data-driven solution was needed.

---

## Solution

I built a machine learning-based churn prediction system that analyzes customer information and predicts whether a customer is likely to churn or remain with the company.

To solve the problem, I:

- prepared and cleaned the customer dataset,
- trained a predictive model using historical customer data,
- saved the trained model so it can be reused easily,
- created a Flask web application that allows users to enter customer details and receive a prediction instantly,
- displayed the predicted outcome, probability score, and confidence level in a simple web interface.

---

## What Was Deployed

The deployed solution is a Flask web app that loads a trained machine learning model from:

- model/customer_churn_model.pkl

When the app starts, it loads this saved model using joblib and uses it to make predictions from the form data submitted by the user.

---

## Features

- Predicts whether a customer is likely to churn
- Shows the churn probability as a percentage
- Displays a confidence level for the prediction
- Provides a simple and interactive web interface
- Can be run locally with Flask

---

## Technologies Used

- Python
- Flask
- Pandas
- NumPy
- Scikit-Learn
- Joblib
- HTML
- CSS

---

## Project Structure

```text
customer_churn_prediction/
├── app.py
├── requirements.txt
├── README.md
├── model/
│   └── customer_churn_model.pkl
├── templates/
│   └── index.html
└── static/
    └── style.css
```

---

## Setup and Installation

```bash
git clone <repository-url>
cd customer_churn_prediction
pip install -r requirements.txt
```

---

## Run the App

Start the application with:

```bash
python app.py
```

Then open your browser and go to:

```text
http://127.0.0.1:5000/
```

Fill in the customer details in the form and submit it to see the prediction result.

---

## How to View the Deployed Model

- The trained model file is stored in model/customer_churn_model.pkl.
- The app loads this file automatically when the Flask server starts.
- Open http://127.0.0.1:5000/ in your browser to use the web interface.

---

## Author

Mohammad Naeem