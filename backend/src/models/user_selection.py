from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import uuid


class UserSelection(BaseModel):
    """
    A specific text selection made by a user for grounding purposes
    """
    id: str = str(uuid.uuid4())
    user_id: Optional[str] = None  # Identifier for the user who made the selection
    content: str  # The selected text content
    chapter_id: str  # Reference to the chapter where the selection was made
    module_id: str  # Reference to the module where the selection was made
    timestamp: datetime = datetime.now()
    metadata: dict = {}  # Additional metadata about the selection context
    selection_type: str = "text"  # Type of selection (e.g., "text", "code", "diagram")
    context_before: Optional[str] = None  # Context before the selection
    context_after: Optional[str] = None  # Context after the selection
    char_start: Optional[int] = None  # Character start position in the original content
    char_end: Optional[int] = None  # Character end position in the original content


class UserSelectionCreateRequest(BaseModel):
    content: str
    chapter_id: str
    module_id: str
    user_id: Optional[str] = None
    metadata: dict = {}
    selection_type: str = "text"
    context_before: Optional[str] = None
    context_after: Optional[str] = None
    char_start: Optional[int] = None
    char_end: Optional[int] = None


class UserSelectionResponse(BaseModel):
    """
    Response for creating a user selection
    """
    id: str
    user_id: Optional[str]
    content: str
    chapter_id: str
    module_id: str
    timestamp: datetime