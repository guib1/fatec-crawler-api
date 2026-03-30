import asyncio
from playwright.async_api import async_playwright

class PlaywrightBase:
    async def __init__(self):
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(headless=False)
        self.page = await self.browser.new_page()

    async def close(self):
        await self.browser.close()
        await self.playwright.stop()
        
    async def click(self, selector):
        await self.page.click(selector)