def verify_transaction(amount, receiver):
    """
    Educational demonstration rules only.
    This does not connect to a bank or move real money.
    """
    if amount <= 0:
        return {
            "status": "Rejected",
            "risk": "High",
            "message": "Amount must be greater than zero."
        }

    if not receiver or not receiver.strip():
        return {
            "status": "Rejected",
            "risk": "High",
            "message": "Receiver name is required."
        }

    if amount > 100000:
        return {
            "status": "Flagged for Review",
            "risk": "High",
            "message": "Amount exceeds the demonstration review threshold."
        }

    if amount > 50000:
        return {
            "status": "Verified - Medium Risk",
            "risk": "Medium",
            "message": "Basic checks passed; transaction is marked medium risk."
        }

    return {
        "status": "Verified",
        "risk": "Low",
        "message": "Basic transaction checks passed."
    }
