import fitz  # PyMuPDF
from typing import Dict, Any

class PDFParser:
    @staticmethod
    def parse(file_path: str) -> Dict[str, Any]:
        """Extract text from PDF file"""
        doc = fitz.open(file_path)
        text = ""
        
        for page in doc:
            text += page.get_text()
        
        doc.close()
        
        return {
            "success": True,
            "text": text,
            "page_count": doc.page_count
        }
