from pydantic import BaseModel, Field
from typing import List, Optional, Dict

class SourceText(BaseModel):
    id: str
    text: str

class AnalyzeRequest(BaseModel):
    text: str = Field(..., min_length=50)
    sources: Optional[List[SourceText]] = None
