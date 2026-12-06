from flask import Flask, render_template, request, jsonify
from database import init_db, save_transaction, get_transactions, get_transaction
from verification import verify_transaction

app = Flask(__name__)

# Create the SQLite database/table when the application starts.
init_db()


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/api/health", methods=["GET"])
def health():
    """Simple endpoint to check whether the API is running."""
    return jsonify({"status": "ok", "message": "Transaction Verification API is running"}), 200


@app.route("/api/verify", methods=["POST"])
def verify():
    """
    Verify and save a transaction.
    Expected JSON: {"sender": "Asha", "receiver": "Ravi", "amount": 2500}
    """
    data = request.get_json(silent=True) or {}

    sender = str(data.get("sender", "")).strip()
    receiver = str(data.get("receiver", "")).strip()

    try:
        amount = float(data.get("amount", 0))
    except (TypeError, ValueError):
        return jsonify({"error": "Amount must be a valid number"}), 400

    if not sender or not receiver:
        return jsonify({"error": "Sender and receiver are required"}), 400

    if amount <= 0:
        return jsonify({"error": "Amount must be greater than zero"}), 400

    result = verify_transaction(amount, receiver)
    transaction_id = save_transaction(sender, receiver, amount, result["status"], result["risk"])

    return jsonify({
        "transaction_id": transaction_id,
        "sender": sender,
        "receiver": receiver,
        "amount": amount,
        "status": result["status"],
        "risk": result["risk"],
        "message": result["message"]
    }), 201


@app.route("/api/transactions", methods=["GET"])
def transaction_history():
    """Return all saved transactions, newest first."""
    return jsonify({"transactions": get_transactions()}), 200


@app.route("/api/transactions/<int:transaction_id>", methods=["GET"])
def transaction_details(transaction_id):
    """Return one saved transaction by its ID."""
    transaction = get_transaction(transaction_id)
    if transaction is None:
        return jsonify({"error": "Transaction not found"}), 404
    return jsonify(transaction), 200


if __name__ == "__main__":
    # use_reloader=False avoids debugger/reloader SystemExit issues in some VS Code setups.
    app.run(debug=True, use_reloader=False)
