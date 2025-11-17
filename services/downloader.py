from playwright.async_api import async_playwright
from interfaces.downloader import IAsyncDownloader
import aiofiles

class AsyncPDFDownloader(IAsyncDownloader):

    async def download(self, url: str) -> bytes:
        async with async_playwright() as pw:
            browser = await pw.chromium.launch(headless=False)
            context = await browser.new_context(accept_downloads=True)
            page = await context.new_page()

            # Go to the page containing PDF links
            await page.goto(url)

            # Get all PDF href strings on the page
            pdf_hrefs = await page.evaluate("""() => {
                const anchors = Array.from(document.querySelectorAll('a[href$=".pdf"], a[href*=".pdf"]'));
                return anchors.map(a => a.href);
            }""")
            print("Found PDF links:", pdf_hrefs)

            if not pdf_hrefs:
                await browser.close()
                raise Exception("No PDF links found on the page")

            # Use the first PDF href
            pdf_href = pdf_hrefs[0]

            # Add 'download' attribute to the anchor with the first PDF href
            await page.eval_on_selector(f'a[href="{pdf_href}"]', "el => el.setAttribute('download', '')")

            # Wait for download after clicking the anchor
            async with page.expect_download() as dl:
                await page.locator(f'a[href="{pdf_href}"]').click()
            download = await dl.value

            # Read bytes directly from downloaded file path
            path = await download.path()
            async with aiofiles.open(path, 'rb') as f:
                file_bytes = await f.read()

            await browser.close()
            return file_bytes
