import sqlite3

def get_db():
    return sqlite3.connect("novara.db", check_same_thread=False)

def init_db():
    conn = get_db()
    conn.execute("CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, password TEXT, full_name TEXT)")
    conn.execute("INSERT OR IGNORE INTO users VALUES ('admin', 'admin123', 'Admin')")
    conn.commit()
    conn.close()

def check_login(username, password):
    conn = get_db()
    cur = conn.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    row = cur.fetchone()
    conn.close()
    return row is not None

def create_user(username, password, full_name=""):
    conn = get_db()
    try:
        conn.execute("INSERT INTO users VALUES (?, ?, ?)", (username, password, full_name))
        conn.commit()
        return True
    except:
        return False
    finally:
        conn.close()

def make_deposit(username, amount):
    return True