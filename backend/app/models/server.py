"""Pydantic model for Server entity.

Includes fields required for monitoring and asset management.
"""

from pydantic import BaseModel, Field, IPvAnyAddress
from typing import Optional

class ServerBase(BaseModel):
    hostname: str
    ip_address: IPvAnyAddress
    location: str
    model: str
    serial_number: str
    status: str = Field(..., description="Operational status e.g. online, offline, maintenance")
    cpu_usage: Optional[float] = Field(None, ge=0, le=100, description="CPU utilization percentage")
    memory_usage: Optional[float] = Field(None, ge=0, le=100, description="Memory utilization percentage")
    temperature: Optional[float] = Field(None, description="CPU temperature in Celsius")
    power_consumption: Optional[float] = Field(None, description="Power consumption in kW")

class ServerCreate(ServerBase):
    pass

class ServerUpdate(ServerBase):
    pass

class Server(ServerBase):
    id: int

    class Config:
        orm_mode = True
