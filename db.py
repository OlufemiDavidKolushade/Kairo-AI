import os

import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

def create_conversation():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO conversations () VALUES ()")
    conn.commit()
    conversation_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return conversation_id

def save_message(conversation_id, role, content):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO messages (conversation_id, role, content) VALUES (%s, %s, %s)",
        (conversation_id, role, content)
    )
    conn.commit()
    cursor.close()
    conn.close()

def load_history(conversation_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT role, content FROM messages WHERE conversation_id = %s ORDER BY id",
        (conversation_id,)
    )
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows 

if __name__ == "__main__":
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO conversations () VALUES ()")
    conn.commit()
    print("Created conversations with id:", cursor.lastrowid)
    cursor.close()
    conn.close()