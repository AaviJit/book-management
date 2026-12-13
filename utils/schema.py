from enum import Enum
from typing import Optional

from pydantic import BaseModel

class BookStatus(str, Enum):
    AVAILABLE = 'AVAILABLE'
    NOT_AVAILABLE = 'NOT_AVAILABLE'

class BookCreate(BaseModel):
    title: str
    author: str
    count: int
    status: BookStatus

class BookUpdate(BaseModel):
    title: Optional[str]= None
    author: Optional[str]= None

class BookResponse(BookCreate):
    id: int
    class Config:
        from_attributes = True