from fastapi import APIRouter, BackgroundTasks
from clusterforge.schemas.node import NodeCreate, NodeResponse
from clusterforge.services.node_service import create_node, update_node_status

router = APIRouter()

@router.post("/", response_model=NodeResponse, status_code=201)
async def add_node(node: NodeCreate, background_tasks: BackgroundTasks):
    new_node = await create_node(node)
    background_tasks.add_task(update_node_status, new_node.id)
    return new_node

@router.get("/{node_id}", response_model=NodeResponse)
async def get_node(node_id: int):
    from clusterforge.models.node import Node
    from clusterforge.database import AsyncSessionLocal
    async with AsyncSessionLocal() as db:
        node = await db.get(Node, node_id)
        if not node:
            raise HTTPException(404, "Node not found")
        return node