import asyncpg
from datetime import datetime
from interfaces.repository import IAsyncFormRepository

class PostgresAsyncFormRepository(IAsyncFormRepository):

    def __init__(self, dsn: str):
        self.dsn = dsn
        self.pool = None

    async def _init_pool(self):
        if self.pool is None:
            self.pool = await asyncpg.create_pool(self.dsn, min_size=1, max_size=10)

    async def get_forms(self):
        await self._init_pool()
        async with self.pool.acquire() as conn:
            rows = await conn.fetch("SELECT * FROM public.forms")
            return [dict(r) for r in rows]

    async def update_hash(self, form_id, new_hash):
        await self._init_pool()
        async with self.pool.acquire() as conn:
            await conn.execute("""
                UPDATE public.forms
                SET hash_code=$1,
                    updated_at=$2
                WHERE id=$3
            """, new_hash, datetime.now(), form_id)
