# Real-Time Fraud Detection Engine

A production-style backend system that detects potentially fraudulent transactions in real time using a **hybrid approach** combining rule-based logic, machine learning, and in-memory data stores.

---

## 🚀 Features

- Real-time transaction scanning using FastAPI
- Rule-based fraud checks (amount, merchant category)
- Redis-based velocity detection (short-term behavior)
- Machine Learning anomaly detection using Isolation Forest
- PostgreSQL for persistent audit storage
- Hybrid risk scoring engine

---

## 🧠 Architecture Overview

**High-level flow:**

Client  
→ FastAPI API  
→ Rule Engine + Redis (velocity) + ML (Isolation Forest)  
→ Decision  
→ PostgreSQL (audit storage)

---

## 📦 Tech Stack

- Python
- FastAPI
- PostgreSQL
- Redis
- scikit-learn
- psycopg2

---

## 🧪 Example API Request

```json
{
  "user_id": "U123",
  "amount": 25000,
  "merchant": "Electronics",
  "location": "Mumbai",
  "timestamp": "2026-01-30T18:40:00"
}
````

---

## 📤 Example API Response

```json
{
  "decision": "blocked",
  "risk_score": 0.87,
  "reasons": [
    "High transaction amount",
    "High transaction velocity",
    "Anomalous transaction pattern detected"
  ]
}
```

---

## 🛠️ How to Run Locally

### Prerequisites

* Python 3.10+
* PostgreSQL running
* Redis running

### Steps

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Start the API:

```bash
uvicorn app.main:app --reload
```

3. Open Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## 📈 Future Improvements

* Train ML model using historical PostgreSQL data
* Add Kafka for high-throughput ingestion
* Add authentication and rate limiting

````


