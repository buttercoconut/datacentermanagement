from pydantic import BaseModel
from typing import Optional

class Server(BaseModel):
    id: int
    ip_address: str
    cpu_usage: float
    memory_usage: float
    status: str
    threshold_cpu: Optional[float] = 80.0
    threshold_memory: Optional[float] = 80.0
