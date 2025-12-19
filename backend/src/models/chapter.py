from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class Chapter(BaseModel):
    """
    A chapter within a book module
    """
    id: str
    module_id: str  # Reference to parent module
    title: str
    number: int  # Sequential chapter number within module (1-3)
    content: str  # The full text content of the chapter
    rag_summary: str  # Summary optimized for RAG embeddings (50-100 words)
    word_count: int
    citations: List[str]  # List of citation references in the chapter
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()
    token_count: Optional[int] = None
    tags: List[str] = []  # Tags for related concepts
    estimated_reading_time_minutes: Optional[int] = None


class ChapterCreateRequest(BaseModel):
    module_id: str
    title: str
    number: int
    content: str
    rag_summary: str
    citations: List[str] = []
    tags: List[str] = []


class ChapterUpdateRequest(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    rag_summary: Optional[str] = None
    citations: Optional[List[str]] = None
    tags: Optional[List[str]] = None
    updated_at: datetime = datetime.now()