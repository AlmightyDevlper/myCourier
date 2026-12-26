import sqlite3

def create_tables():
    conn = sqlite3.connect('mycourier.db')
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS shift_events (
            event_id INTEGER PRIMARY KEY AUTOINCREMENT,
            driver_id INTEGER NOT NULL,
            type TEXT NOT NULL,
            server_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            phone_time TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()

def add_start_shift(driver_id: int):
    conn = sqlite3.connect('mycourier.db')
    c = conn.cursor()

    c.execute('''
        INSERT INTO shift_events (driver_id, type)
        VALUES (?, ?)
    ''', (driver_id, "start"))

    conn.commit()
    conn.close()