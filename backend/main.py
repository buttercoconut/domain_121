from fastapi import FastAPI
from api.vms import router as vms_router

app = FastAPI(title="Virtualization Management API")

app.include_router(vms_router, prefix="/api/vms", tags=["VMs"])

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "ok"}
