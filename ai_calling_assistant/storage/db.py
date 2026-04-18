import psycopg2
from pymongo import MongoClient
from config import POSTGRES_URL, MONGO_URL
from datetime import datetime

# Lazy initialization - connect only when needed
pg_conn = None
mongo_client = None
mongo_db = None

def get_pg_connection():
    """Get PostgreSQL connection with lazy initialization (optional)"""
    global pg_conn
    if pg_conn is None:
        try:
            pg_conn = psycopg2.connect(POSTGRES_URL)
            print("✓ PostgreSQL connected")
        except (psycopg2.OperationalError, Exception) as e:
            print(f"⚠ PostgreSQL not available: {str(e)[:50]}... (continuing without DB)")
            return None
    return pg_conn

def get_mongo_db():
    """Get MongoDB database with lazy initialization (optional)"""
    global mongo_client, mongo_db
    if mongo_client is None:
        try:
            mongo_client = MongoClient(MONGO_URL, serverSelectionTimeoutMS=1000)
            mongo_db = mongo_client.ai_calling
            # Test connection
            mongo_client.admin.command('ping')
            print("✓ MongoDB connected")
        except Exception as e:
            print(f"⚠ MongoDB not available: {str(e)[:50]}... (continuing without DB)")
            mongo_db = None
    return mongo_db

def log_conversation(session_id, user_text, bot_text, source="web"):
    """Log conversation (safe to fail gracefully)"""
    # PostgreSQL for structured logs
    try:
        pg_conn = get_pg_connection()
        if pg_conn:
            cur = pg_conn.cursor()
            cur.execute(
                "INSERT INTO conversations (session_id, user_text, bot_text, source) VALUES (%s, %s, %s, %s)",
                (session_id, user_text, bot_text, source)
            )
            pg_conn.commit()
    except Exception as e:
        print(f"⚠ PostgreSQL log failed: {str(e)[:50]}")
    
    # MongoDB for full transcript
    try:
        mongo_db = get_mongo_db()
        if mongo_db:
            mongo_db.transcripts.insert_one({
                "session_id": session_id,
                "user": user_text,
                "assistant": bot_text,
                "timestamp": datetime.utcnow(),
                "source": source
            })
    except Exception as e:
        print(f"⚠ MongoDB log failed: {str(e)[:50]}")


        