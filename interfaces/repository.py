from abc import ABC, abstractmethod

class IAsyncFormRepository(ABC):

    @abstractmethod
    async def get_forms(self):
        pass

    @abstractmethod
    async def update_hash(self, form_id, new_hash):
        pass
