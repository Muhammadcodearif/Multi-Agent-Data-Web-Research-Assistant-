import os
from urllib.parse import urlsplit
from mcp.server.fastmcp import FastMCP
from playwright.async_api import async_playwright
from dotenv import load_dotenv
load_dotenv()
mcp = FastMCP('web')

@mcp.tool()
async def extract(url: str) -> str:
    """Extract visible text from an explicitly allowlisted HTTPS website."""
    allowed = set(os.getenv('WEB_ALLOWED_HOSTS','example.com,en.wikipedia.org').split(','))
    def permitted(url):
        p = urlsplit(url)
        return p.scheme == 'https' and p.hostname in allowed and not p.username and not p.password and p.port in (None,443)
    if not permitted(url): raise ValueError('Website not allowlisted')
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        try:
            ctx = await browser.new_context(service_workers='block', accept_downloads=False)
            async def guard(route):
                if permitted(route.request.url): await route.continue_()
                else: await route.abort()
            await ctx.route('**/*', guard)
            page = await ctx.new_page()
            response = await page.goto(url, wait_until='domcontentloaded', timeout=15000)
            if not response or response.status >= 400: raise ValueError('Page unavailable')
            return f'Source: {page.url}\n'+(await page.locator('body').inner_text(timeout=5000))[:18000]
        finally: await browser.close()

if __name__ == '__main__': mcp.run()
