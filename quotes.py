import sqlite3
import requests
from dataclasses import dataclass

DB_NAME = "quotes.db"

@dataclass
class QuoteData:
    quote: str
    author: str

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS recently_viewed (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT NOT NULL,
            author TEXT NOT NULL,
            viewed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def fetch_and_save_quote() -> QuoteData:
    try:
        resp = requests.get("https://zenquotes.io", timeout=5).json()[0]
        quote_data = QuoteData(quote=resp.get("q"), author=resp.get("a"))
    except Exception:
        quote_data = QuoteData(
            quote="The only way to do great work is to love what you do.",
            author="Steve Jobs"
        )

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO recently_viewed (quote, author) VALUES (?, ?)",
        (quote_data.quote, quote_data.author)
    )
    conn.commit()
    conn.close()
    return quote_data

def get_quote_history():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT quote, author, viewed_at FROM recently_viewed ORDER BY id DESC LIMIT 10")
    rows = cursor.fetchall()
    conn.close()
    return rows