from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from enum import Enum


class Module(BaseModel):
    """
    A self-contained educational unit covering specific robotics concepts
    """
    id: str
    title: str
    number: int  # Sequential module number (1-4)
    chapters: List[str]  # List of chapter IDs in this module
    description: str
    prerequisites: List[str]  # List of prerequisite concept IDs or module IDs
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()
    word_count: Optional[int] = None
    estimated_completion_hours: Optional[float] = None


class ModuleCreateRequest(BaseModel):
    title: str
    number: int
    description: str
    prerequisites: List[str] = []


class ModuleUpdateRequest(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    prerequisites: Optional[List[str]] = None
    updated_at: datetime = datetime.now()