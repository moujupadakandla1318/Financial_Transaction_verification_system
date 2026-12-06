# API Documentation — Financial Transaction Verification System

## 1. Overview
This project provides a small Flask REST API for validating and recording sample financial transactions. It uses SQLite for storage.

**Important:** This is an academic demonstration. It does not connect to a bank, authenticate real customers, authorize payments, or transfer money. The verification thresholds are sample rules and are not a real fraud-detection model.

## 2. Base URL
When running locally:

`http://127.0.0.1:5000`

## 3. Endpoints

### GET `/api/health`
Checks whether the API is running.

**Successful response — 200**
```json
{
  "status": "ok",
  "message": "Transaction Verification API is running"
}
```

### POST `/api/verify`
Validates a transaction using demonstration rules and saves the result in SQLite.

**Request header:** `Content-Type: application/json`

**Request body**
```json
{
  "sender": "Asha",
  "receiver": "Ravi",
  "amount": 2500
}
```

**Successful response — 201**
```json
{
  "transaction_id": 1,
  "sender": "Asha",
  "receiver": "Ravi",
  "amount": 2500.0,
  "status": "Verified",
  "risk": "Low",
  "message": "Basic transaction checks passed."
}
```

**Possible validation error — 400**
```json
{
  "error": "Sender and receiver are required"
}
```

Demonstration outcomes:
- Amount greater than ₹100,000: `Flagged for Review`, high risk.
- Amount greater than ₹50,000 and up to ₹100,000: `Verified - Medium Risk`.
- Positive amount up to ₹50,000: `Verified`, low risk.
- Missing sender/receiver or non-positive amount: request rejected with HTTP 400.

### GET `/api/transactions`
Returns all saved transactions, newest first.

**Successful response — 200**
```json
{
  "transactions": [
    {
      "id": 1,
      "sender": "Asha",
      "receiver": "Ravi",
      "amount": 2500.0,
      "status": "Verified",
      "risk": "Low",
      "created_at": "2026-12-06 10:30:00"
    }
  ]
}
```

### GET `/api/transactions/{transaction_id}`
Returns one transaction by its numeric ID.

**Successful response — 200:** one transaction object.

**Not found response — 404**
```json
{
  "error": "Transaction not found"
}
```

## 4. Status Codes
| Code | Meaning |
|---|---|
| 200 | Request successful |
| 201 | Transaction created and saved |
| 400 | Invalid input |
| 404 | Transaction ID not found |

## 5. How to Run
1. Install Python 3.
2. Open a terminal in this project folder.
3. (Recommended) Create and activate a virtual environment:
   - Windows: `py -m venv .venv`
   - PowerShell: `.\.venv\Scripts\Activate.ps1`
4. Install dependencies: `python -m pip install -r requirements.txt`
5. Start the server: `python app.py`
6. Open `http://127.0.0.1:5000` in a browser.

## 6. Testing with curl (PowerShell)
Health check:
```powershell
Invoke-RestMethod http://127.0.0.1:5000/api/health
```

Create a sample transaction:
```powershell
$body = @{
  sender = "Asha"
  receiver = "Ravi"
  amount = 2500
} | ConvertTo-Json

Invoke-RestMethod -Uri http://127.0.0.1:5000/api/verify `
  -Method Post -ContentType "application/json" -Body $body
```

Get history:
```powershell
Invoke-RestMethod http://127.0.0.1:5000/api/transactions
```
