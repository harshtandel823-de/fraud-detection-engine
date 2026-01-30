from fastapi import APIRouter
from app.models.schemas import TransactionRequest, FraudResponse
from app.services.fraud_logic import evaluate_transaction
from app.utils.db import get_connection

router = APIRouter()

@router.post("/scan-transaction", response_model=FraudResponse)
def scan_transaction(txn: TransactionRequest):
    decision, score, reasons = evaluate_transaction(txn)

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO transactions
        (user_id, amount, merchant, location, timestamp, risk_score, decision)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """,
        (
            txn.user_id,
            txn.amount,
            txn.merchant,
            txn.location,
            txn.timestamp,
            score,
            decision
        )
    )

    conn.commit()
    cur.close()
    conn.close()

    return {
        "decision": decision,
        "risk_score": score,
        "reasons": reasons
    }
