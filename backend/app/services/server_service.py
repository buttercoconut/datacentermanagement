def get_server(server_id: int):
    # Placeholder: In real implementation, fetch from DB
    if server_id == 1:
        return {
            "id": 1,
            "ip_address": "192.168.1.10",
            "cpu_usage": 75.0,
            "memory_usage": 60.0,
            "status": "active",
        }
    return None

def update_server(server_id: int, server_data):
    # Placeholder: Update DB record
    return server_data
