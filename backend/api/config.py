from fastapi import APIRouter
from typing import Dict, Any
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.config import config

router = APIRouter(prefix="/config", tags=["config"])

@router.get("/agents")
async def get_agents_config() -> Dict[str, Any]:
    """Get current agent configuration"""
    agents = config.get_all_agents()
    return {
        "agents": {
            name: {
                "provider": agent.provider,
                "model": agent.model,
                "api_key_env": agent.api_key_env,
                "temperature": agent.temperature
            }
            for name, agent in agents.items()
        }
    }
