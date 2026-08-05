from typing import Dict, Any, Optional, List
import aiohttp
import json
from .base import BaseProvider

class LocalProvider(BaseProvider):
    def __init__(self, model: str, api_key: str = None, base_url: str = "http://localhost:11434", **kwargs):
        super().__init__(model, api_key or "dummy", **kwargs)
        self.base_url = base_url
    
    async def generate(self, prompt: str, temperature: float = 0.3, **kwargs) -> str:
        timeout = aiohttp.ClientTimeout(total=600, sock_connect=60, sock_read=60)  # 10 minutes total
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": True,
                    "options": {"temperature": temperature}
                }
            ) as response:
                full_response = ""
                buffer = ""
                async for chunk in response.content.iter_chunked(1024):
                    if chunk:
                        buffer += chunk.decode('utf-8')
                        lines = buffer.split('\n')
                        buffer = lines[-1]  # Keep incomplete line in buffer
                        for line in lines[:-1]:
                            line = line.strip()
                            if line:
                                try:
                                    data = json.loads(line)
                                    if "response" in data:
                                        chunk_text = data["response"]
                                        full_response += chunk_text
                                        print(chunk_text, end='', flush=True)
                                    if data.get("done", False):
                                        print()  # New line when done
                                        return full_response
                                except json.JSONDecodeError:
                                    continue
                return full_response
    
    async def generate_with_history(self, messages: List[Dict[str, str]], temperature: float = 0.3, **kwargs) -> str:
        # Build conversation prompt
        prompt = ""
        for msg in messages:
            role = msg["role"]
            content = msg["content"]
            if role == "user":
                prompt += f"User: {content}\n"
            elif role == "assistant":
                prompt += f"Assistant: {content}\n"
        prompt += "Assistant: "
        
        return await self.generate(prompt, temperature, **kwargs)
    
    async def embed(self, text: str) -> List[float]:
        # Use sentence-transformers for local embeddings
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer('all-MiniLM-L6-v2')
        embedding = model.encode(text)
        return embedding.tolist()
