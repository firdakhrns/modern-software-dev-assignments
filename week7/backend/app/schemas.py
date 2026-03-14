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
        if v not in ["Low", "Medium", "High"]:
            raise ValueError('Priority must be Low, Medium, or High')
        return v

class NoteCreate(NoteBase):
    due_date: Optional[str] = None

class NoteRead(NoteBase):
    id: int
    created_at: datetime
    updated_at: datetime
    due_date: Optional[str] = None

    class Config:
        from_attributes = True