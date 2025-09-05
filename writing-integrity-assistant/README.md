# Writing Integrity Assistant

Ethical tool to improve citation, paraphrasing, and similarity awareness. Not for bypassing detectors.

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
uvicorn app.main:app --reload
```
Open: http://127.0.0.1:8000/docs
