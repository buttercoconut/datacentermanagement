"""Server API routes.

Provides CRUD operations for Server entities and a health check
endpoint that triggers the core business logic.
"""

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from ..models.server import Server as ServerModel
from ..services.server_service import (
    get_server_by_id,
    create_server,
    update_server,
    delete_server,
    check_server_health,
)
from ..config import get_db

router = APIRouter()

@router.get("/{server_id}")
async def read_server(server_id: int, db: Session = Depends(get_db)):
    server = get_server_by_id(db, server_id)
    if not server:
        raise HTTPException(status_code=404, detail="Server not found")
    return server

@router.post("/")
async def create_new_server(server: ServerModel, db: Session = Depends(get_db)):
    return create_server(db, server)

@router.put("/{server_id}")
async def update_existing_server(
    server_id: int, server: ServerModel, db: Session = Depends(get_db)
):
    return update_server(db, server_id, server)

@router.delete("/{server_id}")
async def delete_existing_server(server_id: int, db: Session = Depends(get_db)):
    delete_server(db, server_id)
    return {"detail": "Server deleted"}

@router.get("/{server_id}/health")
async def health_check(server_id: int, db: Session = Depends(get_db)):
    return await check_server_health(db, server_id)
