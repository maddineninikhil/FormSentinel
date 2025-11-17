from abc import ABC, abstractmethod

class IAsyncDownloader(ABC):

    @abstractmethod
    async def download(self, url: str) -> bytes:
        pass
