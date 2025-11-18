from fastapi import APIRouter
from clusterforge.services.cluster_service import create_cluster

router = APIRouter()

@router.post("/")
async def create_new_cluster(name: str, description: str = None):
    cluster = await create_cluster(name, description)
    return {"id": cluster.id, "name": cluster.name}