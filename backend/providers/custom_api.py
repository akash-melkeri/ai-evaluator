from typing import Dict, Any, Optional, List
import aiohttp
import json
from .base import BaseProvider

class CustomAPIProvider(BaseProvider):
    def __init__(self, model: str, api_key: str, base_url: str, **kwargs):
        super().__init__(model, api_key, **kwargs)
        self.base_url = base_url
    
    async def generate(self, prompt: str, temperature: float = 0.3, **kwargs) -> str:
        async with aiohttp.ClientSession() as session:
            headers = {"Authorization": f"Bearer {self.api_key}"}
            async with session.post(
                f"{self.base_url}/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "temperature": temperature
                },
                headers=headers
            ) as response:
                result = await response.json()
                return result.get("text", result.get("content", ""))
    
    async def generate_with_history(self, messages: List[Dict[str, str]], temperature: float = 0.3, **kwargs) -> str:
        async with aiohttp.ClientSession() as session:
            headers = {"Authorization": f"Bearer {self.api_key}"}
            async with session.post(
                f"{self.base_url}/chat",
                json={
                    "model": self.model,
                    "messages": messages,
                    "temperature": temperature
                },
                headers=headers
            ) as response:
                result = await response.json()
                return result.get("text", result.get("content", ""))
    
    async def embed(self, text: str) -> List[float]:
        async with aiohttp.ClientSession() as session:
            headers = {"Authorization": f"Bearer {self.api_key}"}
            async with session.post(
                f"{self.base_url}/embed",
                json={"text": text},
                headers=headers
            ) as response:
                result = await response.json()
                return result.get("embedding", [])
