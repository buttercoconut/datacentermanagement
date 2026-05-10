from fastapi import APIRouter, HTTPException
from ..models.server import Server
from ..services.server_service import get_server, update_server

router = APIRouter()

@router.get("/{server_id}")
async def read_server(server_id: int):
    server = get_server(server_id)
    if not server:
        raise HTTPException(status_code=404, detail="Server not found")
    return server

@router.put("/{server_id}")
async def update_server_info(server_id: int, server: Server):
    updated = update_server(server_id, server)
    if not updated:
        raise HTTPException(status_code=404, detail="Server not found")
    return updated
