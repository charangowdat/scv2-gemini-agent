import sqlite3
import json

from pathlib import Path
from datetime import datetime, timezone

from agent import create_chat

# make the path of sqlite db 
DB_PATH = Path(__file__).resolve().parent / "agent_memory.db"

def initialize_database():
  """Create the sessions table if it doesn't exist."""
  
  with sqlite3.connect(DB_PATH) as connection:
    connection.execute("""
          CREATE TABLE IF NOT EXISTS sessions (
            session_id TEXT PRIMARY KEY,
            history_json TEXT NOT NULL,
            updated_at TEXT NOT NULL
          )
      """)
    
def load_history(session_id):
  """Retrieve conversation history from SQLite."""
  
  with sqlite3.connect(DB_PATH) as connection:
    result = connection.execute(
      """
      SELECT history_json
      FROM sessions
      WHERE session_id = ?
      """,
      (session_id,)
    ).fetchone()
    
    if result is None:
      return []
    
    return json.loads(result[0])
  
def save_history(session_id, chat):
  """Serialize Gemini history and save it to SQLite."""
  
  history = [
    item.model_dump(mode="json")
    for item in chat.get_history()
  ]
  
  history_json = json.dumps(history, ensure_ascii=False)
  
  updated_at = datetime.now(timezone.utc).isoformat()
  
  with sqlite3.connect(DB_PATH) as connection:
    connection.execute(
      """
      INSERT INTO sessions(
        session_id,
        history_json,
        updated_at
        )
        VALUES(?, ?, ?)
        
        ON CONFLICT(session_id)
        DO UPDATE SET
          history_json = excluded.history_json,
          updated_at = excluded.updated_at
        """,
        (session_id, history_json, updated_at)
    )
    

def process_message(session_id, user_message):
  """Load, reconstruct, process and save a conversation."""
  
  # 1. Load previous history
  history = load_history(session_id)
  
  # 2. Reconstruct Gemini chat
  chat = create_chat(history=history)
  
  # 3. Send the new message
  response = chat.send_message(user_message)
  
  # 4. Save updated history
  save_history(session_id, chat)
  
  # 5. Return the response
  return response.text


def delete_session(session_id):
  """Permanently delete a conversation from this database."""
  
  with sqlite3.connect(DB_PATH) as connection:
    connection.execute("DELETE FROM sessions WHERE session_id = ?", (session_id,))

#Initialize database when this module loads
initialize_database()