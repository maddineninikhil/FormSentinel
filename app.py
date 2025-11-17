import asyncio
from repositories.postgres_repository import PostgresAsyncFormRepository
from services.downloader import AsyncPDFDownloader
from services.hash_service import SHA256HashService
from services.processor import AsyncFormProcessor

POSTGRES_DSN = (
    "postgresql://forms_huq9_user:DMCOFnXbU3zN3DTmUw8HyewCr2eA5qG3"
    "@dpg-d4clfvqdbo4c73db4us0-a.ohio-postgres.render.com/forms_huq9"
)
async def main():
    repo = PostgresAsyncFormRepository(dsn=POSTGRES_DSN)
    downloader = AsyncPDFDownloader()
    hasher = SHA256HashService(workers=8)

    processor = AsyncFormProcessor(repo, downloader, hasher)

    mismatches = await processor.process_all()

    print("\nMISMATCHED FORMS:")
    for m in mismatches:
        print(m)
        print(m["form"]["form_name"], "→ mismatch")

if __name__ == "__main__":
    asyncio.run(main())
