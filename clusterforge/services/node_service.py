from clusterforge.models.node import Node
from clusterforge.database import AsyncSessionLocal
from clusterforge.core.ssh_client import check_ssh
from fastapi import BackgroundTasks

async def create_node(node_data):
    async with AsyncSessionLocal() as db:
        node = Node(**node_data.dict())
        db.add(node)
        await db.commit()
        await db.refresh(node)
        return node

async def update_node_status(node_id: int, background_tasks: BackgroundTasks):
    background_tasks.add_task(_check_and_update, node_id)

async def _check_and_update(node_id: int):
    from clusterforge.models.node import Node
    async with AsyncSessionLocal() as db:
        node = await db.get(Node, node_id)
        if node:
            success, msg = await check_node_ssh(node.ip_address, node.ssh_port, node.ssh_user)
            node.status = "online" if success else "offline"
            node.last_check = func.now()
            await db.commit()