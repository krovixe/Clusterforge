from clusterforge.models.cluster import Cluster
from clusterforge.database import AsyncSessionLocal

async def create_cluster(name: str, description: str = None):
    async with AsyncSessionLocal() as db:
        cluster = Cluster(name=name, description=description)
        db.add(cluster)
        await db.commit()
        await db.refresh(cluster)
        return cluster

async def get_cluster(cluster_id: int):
    async with AsyncSessionLocal() as db:
        return await db.get(Cluster, cluster_id)