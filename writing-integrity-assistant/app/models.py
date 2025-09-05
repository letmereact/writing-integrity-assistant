from .db import SessionLocal
def log_analysis(word_count:int, sentence_count:int, fk_gl:float):
    with SessionLocal() as s:
        s.execute("INSERT INTO analyses(word_count,sentence_count,fk_gl) VALUES(?,?,?)",(word_count,sentence_count,fk_gl))
        s.commit()
