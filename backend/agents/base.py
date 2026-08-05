from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.config import config
from providers import get_provider

class BaseAgent(ABC):
    def __init__(self, agent_name: str):
        self.agent_name = agent_name
        self.agent_config = config.get_agent_config(agent_name)
        
        if self.agent_config is None:
            raise ValueError(f"Agent config not found for: {agent_name}")
        
        provider_config = config.get_provider_config(self.agent_config.provider)
        api_key = config.get_api_key(self.agent_config.api_key_env)
        
        if api_key is None:
            raise ValueError(f"API key not found for env var: {self.agent_config.api_key_env}")
        
        self.provider = get_provider(
            self.agent_config.provider,
            model=self.agent_config.model,
            api_key=api_key,
            base_url=provider_config.base_url if provider_config else None,
            temperature=self.agent_config.temperature
        )
    
    @abstractmethod
    async def execute(self, **kwargs) -> Dict[str, Any]:
        pass
    
    async def generate(self, prompt: str) -> str:
        return await self.provider.generate(prompt, temperature=self.agent_config.temperature)
    
    async def generate_with_history(self, messages: list) -> str:
        return await self.provider.generate_with_history(messages, temperature=self.agent_config.temperature)
