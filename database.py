import sqlite3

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

