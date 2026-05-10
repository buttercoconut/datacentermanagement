# server_service updated to use health_check
from fastapi import APIRouter, HTTPException
from ..models.server import Server
from ..services.health_check import check_server_health

router = APIRouter()

@router.get("/servers/{server_id}", response_model=Server)
async def get_server(server_id: int):
    # For simplicity, return a single server based on the ID
    if server_id == 1:
        server_dict = {
            "id": 1,
            "ip_address": "192.168.1.10",
            "cpu_usage": 45.0,
            "memory_usage": 60.0,
            "status": "OK"
        }
    elif server_id == 2:
        server_dict = {
            "id": 2,
            "ip_address": "192.168.1.11",
            "cpu_usage": 85.0,
            "memory_usage": 70.0,
            "status": "ALERT"
        }
    else:
        raise HTTPException(status_code=404, detail="Server not found")
    server_obj = Server(**server_dict)
    await check_server_health(server_obj)
    return server_dict

# Endpoint to list all servers
@router.get("/servers", response_model=list[Server])
async def list_servers():
    # Return all servers from the mock data
    return [
        {
            "id": 1,
            "ip_address": "192.168.1.10",
            "cpu_usage": 45.0,
            "memory_usage": 60.0,
            "status": "OK"
        },
        {
            "id": 2,
            "ip_address": "192.168.1.11",
            "cpu_usage": 85.0,
            "memory_usage": 70.0,
            "status": "ALERT"
        }
    ]
