from docx import Document
from typing import Dict, Any

class DOCXParser:
    @staticmethod
    def parse(file_path: str) -> Dict[str, Any]:
        """Extract text from DOCX file"""
        doc = Document(file_path)
        text = ""
        
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        
        return {
            "success": True,
            "text": text,
            "paragraph_count": len(doc.paragraphs)
        }
