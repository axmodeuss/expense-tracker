import sqlite3


DATABASE_PATH = "data/expenses.db"


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_expense(description: str, amount: float):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO expenses (description, amount, date)
        VALUES (?, ?, datetime('now'))
        """,
        (description, amount)
    )

    conn.commit()
    conn.close()


def list_expenses():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, date, description, amount
        FROM expenses
    """)

    data = cursor.fetchall()

    conn.close()

    return data


def delete_expense(expense_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM expenses
        WHERE id = ?
        """,
        (expense_id,)
    )

    conn.commit()
    conn.close()


def exists_expense(expense_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id
        FROM expenses
        WHERE id = ?
        """,
        (expense_id,)
    )

    result = cursor.fetchone()

    conn.close()

    return result is not None


def update_expense(expense_id, description=None, amount=None):
    conn = get_connection()
    cursor = conn.cursor()

    if description is not None and amount is not None:

        cursor.execute(
            """
            UPDATE expenses
            SET description = ?, amount = ?
            WHERE id = ?
            """,
            (description, amount, expense_id)
        )

    elif description is not None:

        cursor.execute(
            """
            UPDATE expenses
            SET description = ?
            WHERE id = ?
            """,
            (description, expense_id)
        )

    elif amount is not None:

        cursor.execute(
            """
            UPDATE expenses
            SET amount = ?
            WHERE id = ?
            """,
            (amount, expense_id)
        )

    conn.commit()
    conn.close()


def summary_expense():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(amount)
        FROM expenses
    """)

    result = cursor.fetchone()

    conn.close()

    return result[0] or 0


def summary_by_month(month):

    month = f"{month:02d}"

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT SUM(amount)
        FROM expenses
        WHERE strftime('%m', date) = ?
        """,
        (month,)
    )

    result = cursor.fetchone()

    conn.close()

    return result[0] or 0