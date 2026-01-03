import mysql.connector

# Reusable MySQL connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Irs7681",
    database="pricepulse"
)

def execute_query(query, params=None):
    """For SELECT queries"""
    cursor = db.cursor()
    try:
        cursor.execute(query, params or ())
        return cursor.fetchall()
    finally:
        cursor.close()


def execute_insert(query, params=None):
    """For INSERT/UPDATE/DELETE queries"""
    cursor = db.cursor()
    try:
        cursor.execute(query, params or ())
        db.commit()
        return cursor.lastrowid  # Return the inserted row ID
    finally:
        cursor.close()
