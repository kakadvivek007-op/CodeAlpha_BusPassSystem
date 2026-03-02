# TASK 3: Cloud-Based Bus Pass System
import uuid
import sqlite3

conn = sqlite3.connect("task3.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tickets (
    ticket_id TEXT,
    passenger TEXT,
    source TEXT,
    destination TEXT,
    price INTEGER
)
""")
conn.commit()

def book_ticket(name, src, dest, price):
    ticket_id = str(uuid.uuid4())
    cursor.execute(
        "INSERT INTO tickets VALUES (?,?,?,?,?)",
        (ticket_id, name, src, dest, price)
    )
    conn.commit()
    print("🎫 Ticket Booked")
    print("Ticket ID:", ticket_id)

book_ticket("Vivek", "Nagpur", "Pune", 500)

conn.close()
