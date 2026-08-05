from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import Dict, Any
import os
import shutil
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from parsers import PDFParser, DOCXParser

router = APIRouter(prefix="/upload", tags=["upload"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/document")
async def upload_document(file: UploadFile = File(...)) -> Dict[str, Any]:
    """Upload and parse a document (PDF or DOCX)"""
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    
    try:
        # Save uploaded file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Parse based on file type
        if file.filename.endswith(".pdf"):
            result = PDFParser.parse(file_path)
        elif file.filename.endswith(".docx"):
            result = DOCXParser.parse(file_path)
        elif file.filename.endswith(".txt"):
            with open(file_path, "r") as f:
                text = f.read()
            result = {"success": True, "text": text}
        elif file.filename.endswith(".md"):
            with open(file_path, "r") as f:
                text = f.read()
            result = {"success": True, "text": text}
        else:
            raise HTTPException(status_code=400, detail="Unsupported file type")
        
        result["filename"] = file.filename
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
