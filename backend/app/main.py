"""FastAPI application entry point.

This file sets up the FastAPI app, includes routers, and configures
middleware such as CORS and logging. It also exposes a simple health
check endpoint for external monitoring tools.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import routers
from .api.server import router as server_router
from .api.network import router as network_router

# Create FastAPI instance
app = FastAPI(
    title="Data Center Management API",
    description="API Gateway for Data Center Management System",
    version="0.1.0",
)

# CORS configuration – allow all origins for demo purposes
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(server_router, prefix="/api/servers", tags=["servers"])
app.include_router(network_router, prefix="/api/networks", tags=["networks"])

# Health check endpoint
@app.get("/health", tags=["health"])
async def health_check():
    return {"status": "ok"}
