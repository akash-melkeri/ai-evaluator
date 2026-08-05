from .base import BaseProvider
from .openai import OpenAIProvider
from .gemini import GeminiProvider
from .anthropic import AnthropicProvider
from .local import LocalProvider
from .custom_api import CustomAPIProvider

PROVIDER_MAP = {
    "openai": OpenAIProvider,
    "gemini": GeminiProvider,
    "anthropic": AnthropicProvider,
    "local": LocalProvider,
    "custom_api": CustomAPIProvider,
}

def get_provider(provider_name: str, **kwargs) -> BaseProvider:
    provider_class = PROVIDER_MAP.get(provider_name)
    if provider_class is None:
        raise ValueError(f"Unknown provider: {provider_name}")
    return provider_class(**kwargs)
