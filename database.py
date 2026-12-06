import sqlite3

DATABASE_NAME = "transactions.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sender TEXT NOT NULL,
                receiver TEXT NOT NULL,
                amount REAL NOT NULL,
                status TEXT NOT NULL,
                risk TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_transaction(sender, receiver, amount, status, risk):
    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO transactions (sender, receiver, amount, status, risk)
            VALUES (?, ?, ?, ?, ?)
        """, (sender, receiver, amount, status, risk))
        return cursor.lastrowid


def get_transactions():
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT id, sender, receiver, amount, status, risk, created_at
            FROM transactions ORDER BY id DESC
        """).fetchall()
        return [dict(row) for row in rows]


def get_transaction(transaction_id):
    with get_connection() as connection:
        row = connection.execute("""
            SELECT id, sender, receiver, amount, status, risk, created_at
            FROM transactions WHERE id = ?
        """, (transaction_id,)).fetchone()
        return dict(row) if row else None
