import asyncio
from playwright.async_api import async_playwright
import os

artifact_dir = r"C:\Users\rahul\.gemini\antigravity\brain\9092f077-b544-4707-9a0a-cf5d908b628d"

targets = {
    "citizen_web": ("http://localhost:3000", "citizen_web.png"),
    "admin_web": ("http://localhost:3001", "admin_web.png"),
    "developer_portal": ("http://localhost:3002", "developer_portal.png"),
    "design_system": ("http://localhost:3002/design-system", "design_system.png"),
    "swagger_api_gateway": ("http://localhost:8000/docs", "swagger_api_gateway.png"),
    "swagger_auth_service": ("http://localhost:8001/docs", "swagger_auth_service.png"),
    "swagger_gis_service": ("http://localhost:8002/docs", "swagger_gis_service.png"),
    "swagger_ai_service": ("http://localhost:4000/docs", "swagger_ai_service.png"),
    "swagger_project_service": ("http://localhost:8006/docs", "swagger_project_service.png")
}

async def capture():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for name, (url, filename) in targets.items():
            page = await browser.new_page()
            # Set viewport for standard desktop display
            await page.set_viewport_size({"width": 1280, "height": 800})
            try:
                print(f"Navigating to {url}...")
                await page.goto(url, wait_until="domcontentloaded", timeout=15000)
                await asyncio.sleep(2) # Give dynamic graphs and content time to render
                save_path = os.path.join(artifact_dir, filename)
                await page.screenshot(path=save_path)
                print(f"Successfully saved screenshot: {save_path}")
            except Exception as e:
                print(f"Failed to capture {url}: {e}")
                # Try saving whatever loaded
                try:
                    save_path = os.path.join(artifact_dir, f"partial_{filename}")
                    await page.screenshot(path=save_path)
                    print(f"Saved partial screenshot: {save_path}")
                except Exception:
                    pass
            finally:
                await page.close()
        await browser.close()

if __name__ == "__main__":
    asyncio.run(capture())
