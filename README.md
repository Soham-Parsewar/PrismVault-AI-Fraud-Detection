# 🛡️ PrismVault

### AI-Powered Financial Fraud Detection Platform

PrismVault is a machine learning–driven fraud detection platform designed to identify suspicious financial transactions through anomaly detection, behavioral analysis, and predictive risk scoring.

The system combines **Isolation Forest** and **Random Forest** models to detect unusual transaction patterns, estimate fraud probability, and provide actionable insights through an interactive analytics dashboard.

---

## 🚀 Overview

Financial institutions process millions of transactions every day, making manual fraud detection impractical and inefficient.

Traditional rule-based systems often struggle to detect emerging fraud patterns and generate excessive false positives.

PrismVault addresses this challenge by leveraging machine learning techniques to automatically identify suspicious transactions, prioritize high-risk activities, and assist analysts in fraud investigation.

---

## 🎯 Key Features

- 🔍 Hybrid Fraud Detection Engine
- 🤖 Isolation Forest for Anomaly Detection
- 🌲 Random Forest for Fraud Classification
- 📊 Interactive Risk Analytics Dashboard
- ⚡ Real-Time Fraud Scoring
- 📈 Transaction Pattern Analysis
- 🚨 High-Risk Transaction Queue
- 📉 Fraud Cluster Visualization
- 📋 Risk-Based Decision Engine

---

## 🏗️ System Architecture

![Architecture](images/architecture.png)

---

## ⚙️ Workflow

```mermaid
flowchart TD

A[Transaction Dataset]
--> B[Data Validation & Cleaning]

B --> C[Feature Engineering]

C --> D[Isolation Forest]

C --> E[Random Forest]

D --> F[Anomaly Score]

E --> G[Fraud Probability]

F --> H[Decision Engine]

G --> H

H --> I[Fraud Classification]

I --> J[Analytics Dashboard]
```

---

## 🧠 Machine Learning Pipeline

### 1. Data Preprocessing

The system processes transaction records and prepares features for machine learning analysis.

Features include:

- Transaction Amount
- Transaction Time
- Transaction Hour
- Normalized Transaction Amount

---

### 2. Anomaly Detection

Isolation Forest is used to identify transactions that deviate significantly from normal behavior patterns.

Output:

- Anomaly Score
- Outlier Detection

---

### 3. Fraud Classification

Random Forest analyzes engineered transaction features and estimates the probability of fraud.

Output:

- Fraud Probability Score
- Risk Classification

---

### 4. Decision Engine

The final fraud prediction combines:

- Anomaly Detection Score
- Fraud Probability
- Risk Threshold Rules

Result:

```text
Fraud
or
Normal
```

---

## 📊 Dashboard Preview

### Main Analytics Dashboard

![Dashboard](images/dashboard.png)

The dashboard provides:

- Total Transactions
- Flagged Fraud Count
- System Confidence Metrics
- Fraud Risk by Hour
- Fraud Cluster Analysis
- High-Risk Transaction Queue

---

## 📈 Fraud Cluster Visualization

![Fraud Clusters](images/fraud_clusters.png)

The visualization highlights suspicious transactions that appear as outliers based on transaction amount and timing patterns.

---

## 📂 Project Structure

```text
PrismVault-AI-Fraud-Detection/
│
├── data/
│   └── transactions.csv
│
├── images/
│   ├── architecture.png
│   ├── dashboard.png
│   └── fraud_clusters.png
│
├── app.py
├── model.py
├── generate_data.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🛠️ Tech Stack

| Category | Technology |
|-----------|------------|
| Language | Python |
| Machine Learning | Scikit-Learn |
| Data Processing | Pandas, NumPy |
| Dashboard | Streamlit |
| Visualization | Plotly |
| Model Types | Isolation Forest, Random Forest |
| Dataset | Synthetic Financial Transactions |

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/Soham-Parsewar/PrismVault-AI-Fraud-Detection.git
```

Navigate into the project:

```bash
cd PrismVault-AI-Fraud-Detection
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

Generate sample transaction data:

```bash
python generate_data.py
```

Launch the dashboard:

```bash
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

---

## 📊 Sample Insights Generated

- Suspicious transaction identification
- Fraud probability estimation
- Risk trend analysis
- Hour-wise fraud distribution
- High-risk transaction prioritization
- Transaction anomaly detection

---

## 🔒 Real-World Applications

- Banking Fraud Detection
- Credit Card Fraud Monitoring
- Digital Payment Security
- FinTech Risk Management
- Transaction Surveillance Systems
- Financial Compliance Monitoring

---

## 🚀 Future Enhancements

- [ ] XGBoost-based fraud detection
- [ ] SHAP Explainable AI integration
- [ ] Real-time API scoring service
- [ ] Live transaction stream processing
- [ ] User authentication system
- [ ] AWS cloud deployment
- [ ] Advanced behavioral profiling
- [ ] Graph-based fraud detection

---

## 🎓 Learning Outcomes

Through this project, I gained hands-on experience with:

- Machine Learning for Anomaly Detection
- Fraud Analytics
- Feature Engineering
- Interactive Dashboard Development
- Data Visualization
- Model Evaluation
- End-to-End ML Application Development

---

## 👨‍💻 Author

### Soham Parsewar

B.Tech Computer Science Engineering

- Machine Learning
- Artificial Intelligence
- Data Analytics
- Software Development

---
