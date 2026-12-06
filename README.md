# Financial Transaction Verification System

## 1. Project Description

The Financial Transaction Verification System is a web-based application developed to verify financial transactions and identify potentially suspicious activities.

The system checks transaction details, applies basic verification rules, assigns risk levels, and stores transaction records in a database.

## 2. Objectives

- To verify financial transactions.
- To validate sender and receiver details.
- To identify potentially suspicious transactions.
- To maintain transaction records.
- To display transaction history.
- To improve basic transaction monitoring.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML | Webpage structure |
| CSS | Website design |
| JavaScript | Frontend functionality |
| SQLite | Database management |

## 4. Project Modules

1. Transaction Management
2. Transaction Verification
3. Fraud Detection
4. Database Management
5. Transaction History
6. API Management

## 5. System Features

- Enter sender and receiver details.
- Enter transaction amount.
- Validate transaction information.
- Identify high-risk transactions.
- Store transaction details.
- View previous transaction records.

## 6. Project Structure

```text
Financial-Transaction-Verification-System/
│
├── app.py
├── database.py
├── verification.py
├── requirements.txt
├── API_Documentation.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## 7. Installation and Execution

Step 1: Install Python.

Step 2: Install Flask.

```bash
pip install -r requirements.txt
```

Step 3: Open the project folder in VS Code.

Step 4: Run the application.

```bash
python app.py
```

Step 5: Open the browser and visit:

```text
http://127.0.0.1:5000
```

## 8. API Documentation

The project provides the following API endpoints:

| Endpoint | Method | Description |
|---|---|---|
| /api/health | GET | Checks API status |
| /api/verify | POST | Verifies a transaction |
| /api/transactions | GET | Displays transaction history |
| /api/transactions/{id} | GET | Displays a specific transaction |

Refer to API_Documentation.md for detailed API information.

## 9. Expected Outcome

The system accepts transaction details, performs basic verification, identifies risk levels, and displays the transaction status.

## 10. Conclusion

The Financial Transaction Verification System demonstrates how web technologies and database management can be used to build a basic financial transaction verification application.

## 11. Future Enhancements

- Advanced fraud detection.
- Secure user authentication.
- Real-time transaction monitoring.
- Admin dashboard.
- Integration with authorized financial APIs.

## 12. Academic Project Notice

This project is developed for educational purposes as part of Software Engineering Project-Based Learning (PBL).

It is a demonstration prototype and does not connect to actual banking systems or process real financial transactions.
