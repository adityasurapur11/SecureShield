import sqlite3
import os

DB_NAME = "secureshield.db"

def get_connection():
    """Establish and return a connection to the SQLite database."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database by creating necessary tables if they do not exist."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        # Create users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        ''')
        
        # Create activity logs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS activity_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                action TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
    finally:
        conn.close()

def log_activity(username, action):
    """Log user activity to the database."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO activity_logs (username, action) VALUES (?, ?)', (username, action))
        conn.commit()
    finally:
        conn.close()

def get_user_logs(username):
    """Retrieve activity logs for a specific user."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT action, timestamp FROM activity_logs WHERE username = ? ORDER BY timestamp DESC', (username,))
        return cursor.fetchall()
    finally:
        conn.close()
