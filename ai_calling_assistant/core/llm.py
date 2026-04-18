from groq import Groq
from config import GROQ_API_KEY
from core.session import get_history, add_to_history
from storage.db import log_conversation   # import from storage/db.py

client = Groq(api_key=GROQ_API_KEY)

def get_llm_response(user_text: str, session_id: str, source: str = "web") -> str:
    # Retrieve conversation history
    history = get_history(session_id)
    messages = [
        {"role": "system", "content": "You are a helpful voice assistant for a job portal."},
        *history,
        {"role": "user", "content": user_text}
    ]
    response = client.chat.completions.create(
        model="llama3-70b-8192",   # or "mixtral-8x7b-32768"
        messages=messages,
        temperature=0.7
    )
    reply = response.choices[0].message.content
    
    # Save to memory (Redis) - safe to fail
    try:
        add_to_history(session_id, user_text, reply)
    except Exception as e:
        print(f"⚠ Could not save to history: {str(e)[:50]}")
    
    # Log to PostgreSQL + MongoDB - safe to fail
    try:
        log_conversation(session_id, user_text, reply, source)
    except Exception as e:
        print(f"⚠ Could not log conversation: {str(e)[:50]}")
    
    return reply