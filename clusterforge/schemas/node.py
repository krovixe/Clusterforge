from pydantic import BaseModel
from typing import Optional

class NodeBase(BaseModel):
    hostname: str
    ip_address: str
    ssh_user: Optional[str] = "root"
    ssh_port: Optional[int] = 22

class NodeCreate(NodeBase):
    cluster_id: int

class NodeResponse(NodeBase):
    id: int
    cluster_id: int
    status: str
    last_check: Optional[str] = None

    class Config:
        from_attributes = True