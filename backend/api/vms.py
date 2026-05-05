from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List
from services.vm_service import VMService

router = APIRouter()

class VMCreateRequest(BaseModel):
    name: str
    cpu: int
    memory_gb: int
    network_id: str
    storage_id: str

class VMResponse(BaseModel):
    id: str
    name: str
    status: str
    cpu: int
    memory_gb: int
    network_id: str
    storage_id: str

# Dependency injection for VMService
vm_service = VMService()

@router.post("/", response_model=VMResponse)
async def create_vm(vm_req: VMCreateRequest):
    try:
        vm = await vm_service.create_vm(vm_req)
        return vm
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/", response_model=List[VMResponse])
async def list_vms():
    return await vm_service.list_vms()

@router.delete("/{vm_id}")
async def delete_vm(vm_id: str):
    await vm_service.delete_vm(vm_id)
    return {"detail": "VM deleted"}

@router.post("/{vm_id}/migrate")
async def migrate_vm(vm_id: str, target_host: str):
    await vm_service.migrate_vm(vm_id, target_host)
    return {"detail": "Migration started"}
