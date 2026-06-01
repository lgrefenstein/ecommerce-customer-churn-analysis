# The Churn Signal

### Turning Customer Behavior into Retention Strategy

**Ironhack Data Analytics Final Project**

---

## Project Overview

Customer churn is one of the most important challenges in e-commerce. Every customer who leaves represents lost future revenue, lower customer lifetime value, and missed growth opportunities.

This project investigates whether customer behavior can be used to identify churn risk before customers leave and how those insights can be translated into actionable retention strategies.

Using a dataset of **50,000 e-commerce customers**, the analysis explores behavioral engagement patterns, purchasing behavior, customer value metrics, and churn outcomes.

The central finding of the project is:

> Customer behavior is a much stronger churn indicator than customer demographics.

---

## Business Questions

This project was structured around four key business questions:

1. What behavioral patterns are associated with customer churn?
2. Do highly engaged customers generate higher customer lifetime value?
3. Are there identifiable customer segments with different retention characteristics?
4. Which customer behaviors may act as early warning indicators for churn?

---

## Dataset

* 50,000 customer records
* 25 customer-level variables
* Binary target variable: `Churned` (0 = Retained, 1 = Churned)

Key feature categories:

### Engagement Metrics

* Login Frequency
* Session Duration
* Pages Per Session

### Purchase Behavior

* Total Purchases
* Average Order Value
* Lifetime Value

### Risk Indicators

* Cart Abandonment Rate
* Days Since Last Purchase

### Customer Information

* Country
* Membership Duration
* Membership Segment
* Signup Information

---

## Project Workflow

### 1. Data Understanding

* Dataset exploration
* Variable review
* Missing value analysis
* Initial business understanding
* Exploratory Data Analysis (EDA)

### 2. Data Cleaning & Preprocessing

* Missing value treatment
* Feature validation
* Distribution checks
* Data quality verification

### 3. Business Analysis

* Churn analysis
* Behavioral comparisons
* Customer segmentation
* Correlation analysis
* Statistical validation (t-tests)

### 4. SQL Retention Analysis

* KPI calculations
* Churn segmentation
* Behavioral risk analysis
* Window functions
* Business-focused reporting queries

### 5. Stakeholder Tools

* Tableau Dashboard
* Streamlit Retention Explorer App

---

## Key Findings

### 1. Behavior Beats Demographics

Country, membership duration, and other demographic characteristics showed little differentiation in churn behavior.

Customer actions were far more informative than customer attributes.

---

### 2. Engagement Predicts Retention

Retained customers consistently showed:

* Higher login frequency
* Longer session duration
* More pages viewed per session

Lower engagement was strongly associated with churn.

---

### 3. Cart Abandonment is a Major Warning Signal

Customers with higher cart abandonment rates were significantly more likely to churn.

This suggests that friction in the purchase journey may contribute directly to customer loss.

---

### 4. High-Risk Customers Can Be Identified Early

A simple behavioral segmentation model produced meaningful results:

| Risk Segment | Churn Rate |
| ------------ | ---------- |
| Low Risk     | 19.4%      |
| Medium Risk  | 23.6%      |
| High Risk    | 47.1%      |

High-risk customers churned more than twice as often as low-risk customers.

---

### 5. Engagement Consistency Matters More Than Purchase Size

Retained customers did not necessarily spend more per order.

Instead, they:

* Purchased more frequently
* Returned more consistently
* Generated slightly higher lifetime value over time

This suggests that habit formation and engagement are stronger retention drivers than isolated large purchases.

---

## Statistical Validation

Independent two-sample t-tests were performed on major behavioral variables:

* Login Frequency
* Session Duration
* Cart Abandonment Rate

All differences were statistically significant.

The results support the conclusion that behavioral engagement is strongly associated with customer retention outcomes.

---

## Business Recommendations

### Immediate Actions

* Launch retention campaigns for high-risk users
* Implement abandoned-cart recovery workflows
* Test targeted incentives for medium-risk customers

### Short-Term Actions

* Conduct customer interviews with churned users
* Analyze checkout funnel drop-off points
* Investigate purchase journey friction

### Long-Term Actions

* Build predictive churn models
* Integrate behavioral risk scoring into CRM systems
* Create ongoing retention monitoring dashboards

---

## Tableau Dashboard

The Tableau dashboard was designed for executive-level monitoring and storytelling.

Features include:

* Churn KPI overview
* Churn distribution
* Engagement vs churn comparison
* Cart abandonment analysis
* Risk segmentation
* Interactive filters

---

## Streamlit Application

The Streamlit app was designed as an operational exploration tool for stakeholders.

Features include:

* Dynamic customer segment filtering
* Churn risk exploration
* Behavioral diagnostics
* Action-oriented recommendations
* Customer-level data exploration
* CSV export functionality

---

## Presentation Slides

Project presentation:

[https://docs.google.com/presentation/d/1BDWm8_UJmZxjVRjLPNRLBn3jVtRhxjCIotdi-kW8g2I/edit?usp=sharing]

---

## Repository Structure

```text
├── data
│   └── cleaned_ecommerce_customer_churn.xlsx
│
├── notebooks
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_cleaning_preprocessing.ipynb
│   └── 03_business_analysis.ipynb
│
├── sql
│   └── retention_analysis.sql
│
├── tableau
│   └── ecommerce_churn_dashboard.twb
│
├── app
│   └── app.py
│
├── requirements.txt
└── README.md
```

---

## Technologies Used

### Data Analysis

* Python
* Pandas
* NumPy

### Data Visualization

* Matplotlib
* Seaborn
* Tableau

### Business Intelligence

* SQL (MySQL)

### Application Development

* Streamlit
* Plotly

### Development Environment

* Jupyter Notebook
* VS Code

---

## Author

**Ludmilla Grefenstein**

Ironhack Data Analytics Bootcamp – Final Project (2026)