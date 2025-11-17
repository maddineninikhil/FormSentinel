import asyncio
from interfaces.repository import IAsyncFormRepository
from interfaces.hash_service import IHashService
from interfaces.downloader import IAsyncDownloader

class AsyncFormProcessor:

    def __init__(
        self,
        repo: IAsyncFormRepository,
        downloader: IAsyncDownloader,
        hasher: IHashService,
        concurrency: int = 20,
    ):
        self.repo = repo
        self.downloader = downloader
        self.hasher = hasher
        self.semaphore = asyncio.Semaphore(concurrency)

    async def _process_one(self, form):
        async with self.semaphore:
            url = form.get("form_url")
            stored_hash = form.get("hash_code")

            try:
                pdf_data = await self.downloader.download(url)
                computed_hash = await self.hasher.compute(pdf_data)
            except Exception as e:
                import traceback
                traceback.print_exc()
                return {"form": form, "error": str(e)}

            if computed_hash != stored_hash:
                return {
                    "form": form,
                    "computed_hash": computed_hash,
                    "stored_hash": stored_hash
                }

            return None

    async def process_all(self):
        forms = await self.repo.get_forms()

        tasks = [self._process_one(f) for f in forms]
        results = await asyncio.gather(*tasks)

        mismatches = [r for r in results if r is not None]

        return mismatches
