from sqlalchemy import String, Integer, ForeignKey, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .cluster import Base

class Node(Base):
    __tablename__ = "nodes"

    id: Mapped[int] = mapped_column(primary_key=True)
    cluster_id: Mapped[int] = mapped_column(ForeignKey("clusters.id"))
    hostname: Mapped[str] = mapped_column(String(100), unique=True)
    ip_address: Mapped[str] = mapped_column(String(45))
    ssh_user: Mapped[str] = mapped_column(String(50), default="root")
    ssh_port: Mapped[int] = mapped_column(Integer, default=22)
    status: Mapped[str] = mapped_column(String(20), default="unknown")
    last_check = mapped_column(DateTime(timezone=True), nullable=True)

    cluster = relationship("Cluster", back_populates="nodes")