from fastapi import FastAPI
from clusterforge.api.cluster import router as cluster_router
from clusterforge.api.node import router as node_router
from clusterforge.database import engine
from clusterforge.models import Base

app = FastAPI(
    title="ClusterForge",
    description="Open-Source Cluster & Node Management",
    version="0.1.0",
    license_info={"name": "MIT", "url": "https://opensource.org/licenses/MIT"}
)

# DB anlegen
@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(cluster_router, prefix="/clusters", tags=["clusters"])
app.include_router(node_router, prefix="/nodes", tags=["nodes"])


@app.get("/")
async def root():
    return {"message": "ClusterForge – Open Source Cluster Management 🚀"}