from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid


class ContentChunk(BaseModel):
    """
    A segment of book content optimized for retrieval and grounding
    """
    id: str = str(uuid.uuid4())
    chapter_id: str  # Reference to parent chapter
    module_id: str  # Reference to parent module
    content: str  # The text content (500-900 tokens)
    embedding: Optional[List[float]] = None  # Vector embedding of the content
    token_count: int
    metadata: Dict[str, Any] = {}  # Additional metadata about the content
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()
    relevance_score: Optional[float] = None  # Relevance score for retrieval
    position_in_chapter: int  # Position of this chunk within the chapter
    heading_context: Optional[str] = None  # Heading context for the chunk


class ContentChunkCreateRequest(BaseModel):
    chapter_id: str
    module_id: str
    content: str
    token_count: int
    metadata: Dict[str, Any] = {}
    position_in_chapter: int
    heading_context: Optional[str] = None


class ContentChunkUpdateRequest(BaseModel):
    content: Optional[str] = None
    embedding: Optional[List[float]] = None
    metadata: Optional[Dict[str, Any]] = None
    updated_at: datetime = datetime.now()