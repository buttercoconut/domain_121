import uuid
import asyncio
from models.vm import VM

class VMService:
    def __init__(self):
        # In-memory store for demo; replace with DB in production
        self._vms = {}

    async def create_vm(self, vm_req):
        vm_id = str(uuid.uuid4())
        vm = VM(
            id=vm_id,
            name=vm_req.name,
            status="provisioning",
            cpu=vm_req.cpu,
            memory_gb=vm_req.memory_gb,
            network_id=vm_req.network_id,
            storage_id=vm_req.storage_id,
        )
        self._vms[vm_id] = vm
        # Simulate async provisioning delay
        await asyncio.sleep(2)
        vm.status = "running"
        return vm

    async def list_vms(self):
        return list(self._vms.values())

    async def delete_vm(self, vm_id: str):
        if vm_id in self._vms:
            del self._vms[vm_id]
        else:
            raise ValueError("VM not found")

    async def migrate_vm(self, vm_id: str, target_host: str):
        # Dummy migration logic
        if vm_id not in self._vms:
            raise ValueError("VM not found")
        vm = self._vms[vm_id]
        vm.status = "migrating"
        await asyncio.sleep(3)
        vm.status = "running"
        return vm
