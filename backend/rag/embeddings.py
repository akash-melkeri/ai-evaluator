from typing import List
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.config import config
from providers import get_provider

class EmbeddingGenerator:
    def __init__(self):
        # Use document_parser agent's provider for embeddings
        agent_config = config.get_agent_config("document_parser")
        provider_config = config.get_provider_config(agent_config.provider)
        api_key = config.get_api_key(agent_config.api_key_env)
        
        self.provider = get_provider(
            agent_config.provider,
            model=agent_config.model,
            api_key=api_key,
            base_url=provider_config.base_url if provider_config else None
        )
    
    async def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding for text"""
        return await self.provider.embed(text)
    
    async def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts"""
        embeddings = []
        for text in texts:
            embedding = await self.generate_embedding(text)
            embeddings.append(embedding)
        return embeddings
