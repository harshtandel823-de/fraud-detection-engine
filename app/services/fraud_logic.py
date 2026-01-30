from app.ml.model import ml_risk_score

def evaluate_transaction(txn):
    rule_score = 0.0
    reasons = []

    # Rule 1: High amount
    if txn.amount > 10000:
        rule_score += 0.6
        reasons.append("High transaction amount")

    # Rule 2: High-risk merchant
    if txn.merchant.lower() in ["electronics", "crypto"]:
        rule_score += 0.2
        reasons.append("High-risk merchant category")

    # ML Features
    features = [
        txn.amount,     # transaction amount
        1,              # placeholder: txns_last_5_min
        txn.amount / 10 # placeholder: avg_amount_user
    ]

    ml_score = ml_risk_score(features)

    # Hybrid scoring
    final_score = 0.6 * rule_score + 0.4 * ml_score

    if ml_score > 0.6:
        reasons.append("Anomalous transaction pattern detected")

    decision = "blocked" if final_score >= 0.7 else "approved"

    return decision, float(round(final_score, 2)), reasons

