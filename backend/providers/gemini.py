from typing import Dict, Any, Optional, List
import google.generativeai as genai
from .base import BaseProvider

class GeminiProvider(BaseProvider):
    def __init__(self, model: str, api_key: str, base_url: str = None, **kwargs):
        super().__init__(model, api_key, **kwargs)
        genai.configure(api_key=api_key)
        self.client = genai.GenerativeModel(model)
    
    async def generate(self, prompt: str, temperature: float = 0.3, **kwargs) -> str:
        result = await self.client.generate_content_async(
            prompt,
            generation_config=genai.GenerationConfig(temperature=temperature),
            **kwargs
        )
        return result.text
    
    async def generate_with_history(self, messages: List[Dict[str, str]], temperature: float = 0.3, **kwargs) -> str:
        chat = self.client.start_chat(history=[
            {"role": msg["role"], "parts": [msg["content"]]} 
            for msg in messages[:-1]
        ])
        result = await chat.send_message_async(
            messages[-1]["content"],
            generation_config=genai.GenerationConfig(temperature=temperature),
            **kwargs
        )
        return result.text
    
    async def embed(self, text: str) -> List[float]:
        model = genai.GenerativeModel("embedding-001")
        result = await model.embed_content_async(text)
        return result.embedding.values
