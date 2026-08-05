import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

class AgentConfig(BaseModel):
    provider: str
    model: str
    api_key_env: str
    temperature: float = 0.3

class ProviderConfig(BaseModel):
    base_url: str

class Config:
    def __init__(self, config_path: str = None):
        if config_path is None:
            config_path = os.path.join(
                os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 
                "config", 
                "agents.yaml"
            )
        
        with open(config_path, 'r') as f:
            self.config_data = yaml.safe_load(f)
        
        self.agents: Dict[str, AgentConfig] = {
            name: AgentConfig(**agent_config)
            for name, agent_config in self.config_data.get('agents', {}).items()
        }
        
        self.providers: Dict[str, ProviderConfig] = {
            name: ProviderConfig(**provider_config)
            for name, provider_config in self.config_data.get('providers', {}).items()
        }
    
    def get_agent_config(self, agent_name: str) -> Optional[AgentConfig]:
        return self.agents.get(agent_name)
    
    def get_provider_config(self, provider_name: str) -> Optional[ProviderConfig]:
        return self.providers.get(provider_name)
    
    def get_api_key(self, env_var: str) -> Optional[str]:
        return os.getenv(env_var)
    
    def get_all_agents(self) -> Dict[str, AgentConfig]:
        return self.agents

config = Config()
