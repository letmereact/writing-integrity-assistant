from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

ENGINE = create_engine("sqlite:///./assistant.db", future=True)
SessionLocal = sessionmaker(ENGINE, expire_on_commit=False, future=True)

def init_db():
    with ENGINE.begin() as conn:
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            word_count INTEGER,
            sentence_count INTEGER,
            fk_gl REAL
        );
        """))
