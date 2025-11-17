import hashlib
import asyncio
from concurrent.futures import ThreadPoolExecutor
from interfaces.hash_service import IHashService

class SHA256HashService(IHashService):

    def __init__(self, workers: int = 8):
        self.pool = ThreadPoolExecutor(max_workers=workers)

    def _hash_sync(self, data: bytes) -> str:
        return hashlib.sha256(data).hexdigest()

    async def compute(self, data: bytes) -> str:
        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(self.pool, self._hash_sync, data)
