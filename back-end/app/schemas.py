from pydantic import BaseModel
from typing import Optional

class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None
    
class TodoCrear(TodoBase):
    pass

class TodoResponse(TodoBase):
    id: int
    completed: bool
    
    class Config:
        orm_mode = True
