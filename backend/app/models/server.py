from pydantic import BaseModel

class Server(BaseModel):
    id: int
    ip_address: str
    cpu_usage: float
    memory_usage: float
    status: str
