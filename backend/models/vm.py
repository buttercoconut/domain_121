from pydantic import BaseModel
from typing import Optional

class VM(BaseModel):
    id: str
    name: str
    status: str
    cpu: int
    memory_gb: int
    network_id: str
    storage_id: str
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
