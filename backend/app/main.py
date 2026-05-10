from fastapi import FastAPI
from .api.server import router as server_router

app = FastAPI(title='Data Center Management API')

app.include_router(server_router)

# Dummy health check endpoint
@app.get('/health')
def health_check():
    return {'status': 'healthy'}
