from abc import ABC, abstractmethod

class IHashService(ABC):

    @abstractmethod
    async def compute(self, data: bytes) -> str:
        pass
