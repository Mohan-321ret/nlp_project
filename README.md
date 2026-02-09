# AI-Driven Sales Forecasting & Customer Feedback Intelligence System

## 📌 Project Overview
This project implements an AI-driven retail analytics system that forecasts future sales and analyzes customer feedback to generate actionable business insights.  
It combines **time series forecasting**, **NLP-based sentiment analysis**, and a **GenAI-style narrative insight layer** into a fully automated end-to-end pipeline.

---

## 🎯 Objectives
- Forecast future retail sales using historical data
- Capture seasonality and external influencing factors
- Analyze unstructured customer feedback using NLP
- Generate human-readable business insights
- Automate the complete ML workflow

---

## ⚙️ Key Features

### 🔹 Sales Forecasting
- ARIMA – baseline time series forecasting
- SARIMA – seasonal pattern modeling
- SARIMAX – forecasting with external factors (promotions)

### 🔹 Customer Feedback Intelligence
- Text preprocessing
- Sentiment classification (positive / negative)
- TF-IDF + Logistic Regression based NLP model

### 🔹 GenAI-Assisted Insights
- Combines forecast outputs and customer sentiment
- Automatically generates narrative business insights
- Saves insights for reporting and decision-making

### 🔹 End-to-End Automation
- Script-based execution (no notebooks)
- Reproducible and scalable pipeline
- Single command execution

---

## 📊 Dataset Description

### Sales Dataset
- **date** – Time index
- **sales** – Sales value
- **promotion** – External factor (0 = No promotion, 1 = Promotion)

### Customer Feedback Dataset
- **feedback** – Raw customer review text
- **sentiment** – Labeled sentiment (positive / negative)

> Synthetic datasets were used to simulate real-world retail scenarios due to confidentiality constraints in actual retail data.

---

