# storage/models.py
from sqlalchemy import Column, Integer, String, Text, DateTime, BigInteger
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Conversation(Base):
    """PostgreSQL table for structured conversation logs"""
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String(255), nullable=False, index=True)
    user_text = Column(Text, nullable=False)
    bot_text = Column(Text, nullable=False)
    source = Column(String(50), default="web")  # web, cli, sip
    created_at = Column(DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "session_id": self.session_id,
            "user_text": self.user_text,
            "bot_text": self.bot_text,
            "source": self.source,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

# MongoDB schema example (used in db.py for validation – optional)
MONGO_CONVERSATION_SCHEMA = {
    "bsonType": "object",
    "required": ["session_id", "user", "assistant", "timestamp", "source"],
    "properties": {
        "session_id": {"bsonType": "string"},
        "user": {"bsonType": "string"},
        "assistant": {"bsonType": "string"},
        "timestamp": {"bsonType": "date"},
        "source": {"bsonType": "string"},
        "call_recording_url": {"bsonType": "string"},  # optional for future S3 links
    }
}