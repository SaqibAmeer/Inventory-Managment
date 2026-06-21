import sqlite3

def connect():
    return sqlite3.connect("inventory.db")

def create_tables():
    db = connect()
    cursor = db.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price REAL,
        quantity INTEGER

    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id INTEGER,
        quantity INTEGER,
        total REAL

    )
    """)

    db.commit()
    db.close()