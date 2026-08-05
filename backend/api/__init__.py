from .upload import router as upload_router
from .evaluate import router as evaluate_router
from .config import router as config_router

__all__ = ["upload_router", "evaluate_router", "config_router"]
