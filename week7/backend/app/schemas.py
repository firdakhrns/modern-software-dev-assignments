from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime

class NoteBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    content: str
    priority: str = Field(default="Medium")

    @field_validator('priority')
    @classmethod
    def validate_priority(cls, v: str) -> str:
        allowed = ["Low", "Medium", "High"]
        if v not in allowed:
            raise ValueError(f'Priority must be one of {allowed}')
        return v

class NoteCreate(NoteBase):
    due_date: Optional[str] = None

class NotePatch(BaseModel):
    title: Optional[str] = Field(None, min_length=3, max_length=100)
    content: Optional[str] = None
    priority: Optional[str] = None
    due_date: Optional[str] = None

class NoteRead(NoteBase):
    id: int
    created_at: datetime
    updated_at: datetime
    due_date: Optional[str] = None

    class Config:
        from_attributes = True