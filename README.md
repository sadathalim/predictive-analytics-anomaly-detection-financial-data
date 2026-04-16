# Predictive Analytics and Anomaly Detection System for Financial Data

## Project Overview

This project is an end to end financial analytics solution that I built to show how raw financial activity can be converted into useful business insights through a clean data pipeline, predictive analysis, anomaly detection, and an interactive dashboard. The project is designed around the kind of reporting, KPI tracking, and risk analysis work that I have handled across banking and financial services.

The main goal of this solution is to help a business team monitor revenue movement, expense trends, customer and branch level risk signals, and unusual transaction behavior in a simple and reliable way. Instead of working with disconnected reports and manual spreadsheet analysis, this project creates one structured flow that reads raw data, validates it, prepares analytics ready datasets, calculates trends, flags anomalies, and publishes the results to a dashboard.

## Business Problem

Financial teams often struggle with data quality issues, time consuming manual reporting, and limited visibility into unusual patterns. This project addresses those issues by creating a repeatable process for checking data quality, preparing clean datasets, tracking trend movement across months, estimating expected values, flagging unusual activity, and presenting the final results in a dashboard.

## Solution Summary

The project has four connected layers.

The first layer creates or reads raw financial transaction and account level data.

The second layer runs a processing pipeline that cleans data, validates key fields, creates monthly summaries, calculates trend metrics, and prepares risk features.

The third layer applies simple predictive analytics and anomaly detection logic using Python with Pandas and NumPy. This includes expected trend estimation, deviation checks, and account level anomaly scoring.

The fourth layer converts the output into JSON and launches a professional dashboard built with HTML, CSS, and JavaScript.

## Tech Stack

Python  
Pandas  
NumPy  
SQL  
HTML  
CSS  
JavaScript

## Key Features

Financial transaction data simulation for realistic analysis  
Data cleaning and validation checks  
Monthly KPI reporting  
Branch and segment level aggregation  
Trend based expected value calculation  
Anomaly scoring using statistical and business rule logic  
High risk account identification  
Dashboard with charts, KPI cards, alerts, and detailed tables  
Single run command that prepares data and opens the dashboard

## Project Structure

```text
predictive-analytics-anomaly-detection-financial-data/
├── dashboard/
│   ├── index.html
│   ├── css/
│   │   └── styles.css
│   ├── js/
│   │   └── app.js
│   └── data/
│       ├── summary.json
│       ├── monthly_forecast.json
│       ├── anomaly_distribution.json
│       ├── high_risk_accounts.json
│       ├── branch_performance.json
│       └── data_quality.json
├── data/
│   ├── raw/
│   │   ├── transactions.csv
│   │   └── accounts.csv
│   ├── processed/
│   │   ├── cleaned_transactions.csv
│   │   ├── monthly_metrics.csv
│   │   └── account_risk_metrics.csv
│   └── output/
│       ├── anomaly_report.csv
│       ├── monthly_forecast.csv
│       ├── branch_performance.csv
│       └── dashboard_master.csv
├── docs/
│   └── dashboard_notes.md
├── sql/
│   └── financial_analysis_queries.sql
├── src/
│   ├── config.py
│   ├── generate_sample_data.py
│   ├── data_quality.py
│   ├── etl_pipeline.py
│   ├── predictive_analytics.py
│   ├── anomaly_detection.py
│   ├── dashboard_builder.py
│   ├── launch_dashboard.py
│   └── run_project.py
├── requirements.txt
└── README.md
```

## How to Run

### Windows

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python src\run_project.py
```

### Mac or Linux

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python src/run_project.py
```

## What Happens When You Run It

The run command creates sample data if needed, processes the data, calculates predictive and anomaly outputs, builds dashboard JSON files, starts a local server, and opens the dashboard in your browser.

The dashboard usually opens on:

```text
http://127.0.0.1:8000
```

## Main Output Files

`data/output/monthly_forecast.csv` contains monthly trend and expected value data.

`data/output/anomaly_report.csv` contains account level anomaly scores and alert reasons.

`data/output/branch_performance.csv` contains branch wise revenue and risk summary.

`data/output/dashboard_master.csv` contains a business ready combined output for additional reporting.

## Why This Project Fits My Profile

This project reflects my experience in KPI analysis, Python automation, ETL workflows, financial performance reporting, anomaly detection, and stakeholder focused analytics delivery. It shows how I approach a financial reporting problem from both a business and technical perspective.
