from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.repo_parser import RepoParser

router = APIRouter(prefix="/repository", tags=["repository"])

class RepositoryUpload(BaseModel):
    repo_url: str
    branch: Optional[str] = "main"

@router.post("/parse")
async def parse_repository(repo: RepositoryUpload) -> Dict[str, Any]:
    """Parse a git repository and extract code and documentation"""
    try:
        parser = RepoParser(repo.repo_url, repo.branch)
        parsed_data = parser.parse()
        
        # Generate combined text for evaluation
        combined_text = parser.get_combined_text(parsed_data)
        
        return {
            "success": True,
            "parsed_data": parsed_data,
            "combined_text": combined_text
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
