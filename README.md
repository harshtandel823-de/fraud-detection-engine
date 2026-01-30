\# Real-Time Fraud Detection Engine



A backend system that detects potentially fraudulent transactions in real time using a \*\*hybrid approach\*\* combining rule-based logic, machine learning, and in-memory data stores.



---



\## 🚀 Features



\- Real-time transaction scanning using FastAPI

\- Rule-based fraud checks (amount, merchant category, velocity)

\- Machine Learning anomaly detection using Isolation Forest

\- Redis for real-time velocity tracking

\- PostgreSQL for persistent audit storage

\- Hybrid risk scoring engine



---



\## 🧠 Architecture Overview



\- \*\*FastAPI\*\* → API layer \& request validation

\- \*\*Redis\*\* → Short-term memory (transaction velocity)

\- \*\*Isolation Forest\*\* → Anomaly detection on transaction patterns

\- \*\*PostgreSQL\*\* → Long-term storage for audit and analysis





---



\## 📦 Tech Stack



\- Python

\- FastAPI

\- PostgreSQL

\- Redis

\- scikit-learn

\- psycopg2



---



\## 🧪 Example API Request



```json

{

&nbsp; "user\_id": "U123",

&nbsp; "amount": 25000,

&nbsp; "merchant": "Electronics",

&nbsp; "location": "Mumbai",

&nbsp; "timestamp": "2026-01-30T18:40:00"

}



Example Response

{

&nbsp; "decision": "blocked",

&nbsp; "risk\_score": 0.87,

&nbsp; "reasons": \[

&nbsp;   "High transaction amount",

&nbsp;   "High transaction velocity",

&nbsp;   "Anomalous transaction pattern detected"

&nbsp; ]

}



🛠️ How to Run Locally



Start Redis



Start PostgreSQL



Install dependencies:



pip install -r requirements.txt





Run the server:



uvicorn app.main:app --reload





Open Swagger UI:



http://127.0.0.1:8000/docs

