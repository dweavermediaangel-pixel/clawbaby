import os
import asyncio
from playwright.async_api import async_playwright
from google import genai
from google.genai import types

API_KEY = "AIzaSyDTYa2RTmbAI6ncX763pHD8zqcZOzD3ygE"
client = genai.Client(api_key=API_KEY)

async def run_vision_task(target_url):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto(target_url, wait_until="networkidle")
        screenshot = await page.screenshot(type="png")
        await browser.close()
        
        response = client.models.generate_content(
            model="gemini-2.5-flash",  # ✅ 修这里
            contents=[
                "你是一个网页视觉助手。请分析这张网页截图，简述内容并列出主要的按钮名称。",
                types.Part.from_bytes(data=screenshot, mime_type="image/png")
            ]
        )
        print(f"\n--- 网页分析结果 ({target_url}) ---\n")
        print(response.text)

if __name__ == "__main__":
    asyncio.run(run_vision_task("https://github.com"))
