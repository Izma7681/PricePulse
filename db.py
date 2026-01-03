# db.py
import mysql.connector

# ---------- DATABASE CONNECTION ----------
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Irs7681",  # your MySQL password
    database="pricepulse"
)
