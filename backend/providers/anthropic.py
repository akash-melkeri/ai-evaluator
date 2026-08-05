from typing import Dict, Any, Optional, List
from anthropic import AsyncAnthropic
from .base import BaseProvider

class AnthropicProvider(BaseProvider):
    def __init__(self, model: str, api_key: str, base_url: str = None, **kwargs):
        super().__init__(model, api_key, **kwargs)
        self.client = AsyncAnthropic(
            api_key=api_key,
            base_url=base_url or "https://api.anthropic.com"
        )
    
    async def generate(self, prompt: str, temperature: float = 0.3, **kwargs) -> str:
        response = await self.client.messages.create(
            model=self.model,
            max_tokens=4096,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            **kwargs
        )
        return response.content[0].text
    
    async def generate_with_history(self, messages: List[Dict[str, str]], temperature: float = 0.3, **kwargs) -> str:
        response = await self.client.messages.create(
            model=self.model,
            max_tokens=4096,
            messages=messages,
            temperature=temperature,
            **kwargs
        )
        return response.content[0].text
    
    async def embed(self, text: str) -> List[float]:
        # Anthropic doesn't have embeddings API, use OpenAI as fallback
        from openai import AsyncOpenAI
        client = AsyncOpenAI(api_key=self.api_key)
        response = await client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return response.data[0].embedding
