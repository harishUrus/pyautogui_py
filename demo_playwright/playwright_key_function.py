import asyncio
from playwright.async_api import async_playwright 

async def playwright_function():
    async with async_playwright() as p:
        #to launch web-browser step1:
          browser = await p.chromium.launch(headless=False)
        # tp create New page
          pages = await browser. new_page()
        #Navigation
          await pages.goto("https://www.youtube.com/")

          await pages.wait_for_timeout(10000)
          #css-selector
          
          await browser.close()
if __name__== "__main__" :
     asyncio.run(playwright_function())        
         