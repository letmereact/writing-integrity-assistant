from fastapi import FastAPI
from .db import init_db

app = FastAPI(title="Writing Integrity Assistant", version="0.1.0")

@app.on_event("startup")
def _startup(): init_db()

@app.get("/")
def root():
    return {"msg":"Writing Integrity Assistant API running"}
