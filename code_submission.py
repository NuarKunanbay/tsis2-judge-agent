import json


def evaluate_contract_risk(file_path: str) -> dict:
    """
    Junior developer submission.
    NOTE: This intentionally fails some PRD requirements for the Judge Agent to catch.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Assume data is always a list of clauses
    clauses = data

    risk_score = 0
    missing_fields = []

    for clause in clauses:
        # INTENTIONAL FLAW:
        # - Does not validate that id, text, and category exist before using them.
        # - Does not record missing fields in missing_fields.
        category = clause.get("category")
        text = clause.get("text", "")

        if category == "missing_mandatory_clause":
            risk_score += 20

        if "penalty" in text.lower():
            risk_score += 10

    result = {
        "risk_score": risk_score,
        "num_clauses": len(clauses),
        # INTENTIONAL FLAW:
        # - missing_fields is always empty, even if keys are missing.
        "missing_fields": missing_fields,
    }

    # INTENTIONAL FLAWS VS PRD:
    # - No FileNotFoundError handling.
    # - No malformed JSON handling.
    # - Does not set risk_score = -1 or missing_fields = ["malformed_json"] on JSON errors.

    return result


if __name__ == "__main__":
    # Simple manual test hook
    print(evaluate_contract_risk("sample_contract_clauses.json"))

