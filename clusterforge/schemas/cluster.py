from pydantic import BaseModel
from typing import Optional, List
from .node import NodeResponse

class ClusterBase(BaseModel):
    name: str
    description: Optional[str] = None

class ClusterCreate(ClusterBase):
    pass

class ClusterResponse(ClusterBase):
    id: int
    created_at: str
    nodes: List[NodeResponse] = []

    class Config:
        from_attributes = True