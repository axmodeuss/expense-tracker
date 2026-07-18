import sqlite3
import datetime

DATABASE_PATH = "data/expenses.db"

def get_connection():
	return sqlite3.connect(DATABASE_PATH)

def initialize_database():	 
	conn = get_connection()
	cursor = conn.cursor()

	cursor.execute("""CREATE TABLE IF NOT EXISTS expenses (
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		description TEXT NOT NULL,
		amount REAL NOT NULL,
		date TEXT NOT NULL
	)""")
	conn.commit()
	conn.close()

def add_expense(description: str,amount:float):
	conn = get_connection()
	cursor = conn.cursor()

	cursor.execute(
		"INSERT INTO expenses (description, amount, date) VALUES (?, ?, ?)",
		(description, amount, datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
	)
	conn.commit()
	conn.close()

def list_expenses():
	conn= get_connection()
	cursor = conn.cursor()

	cursor.execute("""SELECT id, date,description,amount FROM expenses""")
	data = cursor.fetchall()
	conn.close()
	return data

def delete_expense(id):
	conn=get_connection()
	cursor= conn.cursor()

	cursor.execute("DELETE FROM expenses WHERE id = ?",(id,))
	
	conn.commit()
	conn.close()

def exists_expense(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM expenses WHERE id = ?",
        (id,)
    )

    result = cursor.fetchone()

    conn.close()

    return result is not None





