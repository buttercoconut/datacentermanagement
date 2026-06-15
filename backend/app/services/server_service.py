"""Core business logic for server health checks.

The `check_server_health` function simulates a call to an
external monitoring agent (e.g. IPMI).  It compares the current
metrics against configured thresholds and publishes an event to
Kafka if any threshold is exceeded.
"""

import asyncio
from sqlalchemy.orm import Session
from fastapi import HTTPException

from ..config import get_kafka_producer
from ..models.server import Server
from ..config import get_db

# Thresholds – in a real system these would be configurable per server
CPU_THRESHOLD = 85.0
MEMORY_THRESHOLD = 90.0
TEMP_THRESHOLD = 80.0
POWER_THRESHOLD = 5.0

async def get_server_by_id(db: Session, server_id: int) -> Server | None:
    return db.query(Server).filter(Server.id == server_id).first()

async def create_server(db: Session, server: Server):
    db.add(server)
    db.commit()
    db.refresh(server)
    return server

async def update_server(db: Session, server_id: int, server: Server):
    db_server = db.query(Server).filter(Server.id == server_id).first()
    if not db_server:
        raise HTTPException(status_code=404, detail="Server not found")
    for key, value in server.dict(exclude_unset=True).items():
        setattr(db_server, key, value)
    db.commit()
    db.refresh(db_server)
    return db_server

async def delete_server(db: Session, server_id: int):
    db_server = db.query(Server).filter(Server.id == server_id).first()
    if not db_server:
        raise HTTPException(status_code=404, detail="Server not found")
    db.delete(db_server)
    db.commit()

async def check_server_health(db: Session, server_id: int):
    """Simulate a health check and publish alerts via Kafka."""
    server = get_server_by_id(db, server_id)
    if not server:
        raise HTTPException(status_code=404, detail="Server not found")

    alerts = []
    if server.cpu_usage is not None and server.cpu_usage > CPU_THRESHOLD:
        alerts.append("CPU usage high")
    if server.memory_usage is not None and server.memory_usage > MEMORY_THRESHOLD:
        alerts.append("Memory usage high")
    if server.temperature is not None and server.temperature > TEMP_THRESHOLD:
        alerts.append("Temperature high")
    if server.power_consumption is not None and server.power_consumption > POWER_THRESHOLD:
        alerts.append("Power consumption high")

    # Publish to Kafka if any alert
    if alerts:
        producer = get_kafka_producer()
        event = {
            "server_id": server_id,
            "alerts": alerts,
            "timestamp": asyncio.get_event_loop().time(),
        }
        producer.send("server_health", value=event)
        producer.flush()

    return {"alerts": alerts, "metrics": server}
