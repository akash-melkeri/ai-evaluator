from typing import Dict, Any, Optional, List
from openai import AsyncOpenAI
from .base import BaseProvider

class OpenAIProvider(BaseProvider):
    def __init__(self, model: str, api_key: str, base_url: str = None, **kwargs):
        super().__init__(model, api_key, **kwargs)
        self.client = AsyncOpenAI(
            api_key=api_key,
            base_url=base_url or "https://api.openai.com/v1"
        )
    
    async def generate(self, prompt: str, temperature: float = 0.3, **kwargs) -> str:
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            **kwargs
        )
        return response.choices[0].message.content
    
    async def generate_with_history(self, messages: List[Dict[str, str]], temperature: float = 0.3, **kwargs) -> str:
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            **kwargs
        )
        return response.choices[0].message.content
    
    async def embed(self, text: str) -> List[float]:
        response = await self.client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return response.data[0].embedding
