import os

import httpx
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://api.quickcommerceapi.com"


class QuickCommerceClient:

    def __init__(self):
        self.api_key = os.getenv("quick_commerce_api_key")

        if not self.api_key:
            raise ValueError("QuickCommerce API key not found in .env")

        self.client = httpx.AsyncClient(
            base_url=BASE_URL,
            headers={
                "X-API-Key": self.api_key
            },
            timeout=30.0
        )

    async def get(self, endpoint: str, params: dict | None = None):
        response = await self.client.get(
            endpoint,
            params=params
        )

        response.raise_for_status()
        return response.json()

    async def close(self):
        await self.client.aclose()