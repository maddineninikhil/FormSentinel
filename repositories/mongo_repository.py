from motor.motor_asyncio import AsyncIOMotorClient
from interfaces.repository import IAsyncFormRepository
from datetime import datetime

class MongoAsyncFormRepository(IAsyncFormRepository):

    def __init__(self, uri: str, db_name: str, coll: str):
        client = AsyncIOMotorClient(uri)
        self.collection = client[db_name][coll]

    async def get_forms(self):
        cursor = self.collection.find({})
        return [doc async for doc in cursor]

    async def update_hash(self, form_id, new_hash):
        await self.collection.update_one(
            {"_id": form_id},
            {
                "$set": {
                    "hash_code": new_hash,
                    "updated_at": datetime.utcnow().isoformat()
                }
            }
        )
