import psycopg2
from psycopg2.extras import RealDictCursor
import datetime

# Database connection parameters
DB_HOST = "localhost"
DB_NAME = "personal_care_chatbot"
DB_USER = "postgres"
DB_PASSWORD = "ara@123"

def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

def create_tables():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id SERIAL PRIMARY KEY,
            user_message TEXT,
            bot_response TEXT,
            created_at TIMESTAMP DEFAULT NOW()
        );
    """)
    conn.commit()
    cur.close()
    conn.close()

def log_conversation(user_message, bot_response):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO conversations (user_message, bot_response) VALUES (%s, %s)",
        (user_message, bot_response)
    )
    conn.commit()
    cur.close()
    conn.close()

# Create table on import
create_tables()