from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uuid


class StudentQuery(BaseModel):
    """
    A question submitted by a student requiring information from the book's content
    """
    id: str = str(uuid.uuid4())
    student_id: Optional[str] = None  # Identifier for the student (optional for anonymous)
    query_text: str  # The text of the student's question
    selected_text: Optional[str] = None  # Optional text that the query is specifically about (for grounding mode)
    timestamp: datetime = datetime.now()
    relevant_chunks: List[str] = []  # List of content chunk IDs that were retrieved
    source_module: Optional[str] = None  # Module where the answer was found (if applicable)
    query_type: Optional[str] = None  # Type of query (e.g., "factual", "conceptual", "application")
    is_grounding_query: bool = False  # Whether this query uses user-selected text grounding mode
    language: str = "en"  # Language of the query


class StudentQueryCreateRequest(BaseModel):
    query_text: str
    selected_text: Optional[str] = None
    student_id: Optional[str] = None
    is_grounding_query: bool = False
    language: str = "en"


class StudentQueryResponse(BaseModel):
    """
    Response for creating a new query, potentially including initial processing results
    """
    id: str
    student_id: Optional[str]
    query_text: str
    timestamp: datetime
    status: str = "received"  # Status of the query processing