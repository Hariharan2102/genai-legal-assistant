HIGH_RISK_KEYWORDS = [
    "indemnify", "penalty", "liquidated damages", "non-compete",
    "sole discretion", "unilateral", "terminate without cause",
    "auto-renewal", "lock-in", "exclusive", "arbitration"
]

def get_clause_risk(clause_text):
    text = clause_text.lower()

    for kw in HIGH_RISK_KEYWORDS:
        if kw in text:
            return "High"

    if len(text) > 500:
        return "Medium"

    return "Low"


def get_contract_risk(clauses):
    scores = {"Low": 1, "Medium": 2, "High": 3}
    total = sum(scores[get_clause_risk(c)] for c in clauses)
    avg = total / len(clauses)

    if avg >= 2.3:
        return "High"
    elif avg >= 1.6:
        return "Medium"
    else:
        return "Low"
