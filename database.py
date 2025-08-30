
import sqlite3

def init_db():
    conn = sqlite3.connect("vault.db")
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS passwords (
            id INTEGER PRIMARY KEY,
            service TEXT,
            username TEXT,
            password TEXT,
            key2 TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_entry(service, username, encrypted_password, key2):
    conn = sqlite3.connect("vault.db")
    c = conn.cursor()
    c.execute("INSERT INTO passwords (service, username, password, key2) VALUES (?, ?, ?, ?)",
              (service, username, encrypted_password, key2))
    conn.commit()
    conn.close()

def get_all_entries():
    conn = sqlite3.connect("vault.db")
    c = conn.cursor()
    c.execute("SELECT * FROM passwords")
    data = c.fetchall()
    conn.close()
    return data

def delete_entry(entry_id):
    conn = sqlite3.connect("vault.db")
    c = conn.cursor()
    c.execute("DELETE FROM passwords WHERE id = ?", (entry_id,))
    conn.commit()
    conn.close()
