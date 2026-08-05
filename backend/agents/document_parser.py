from typing import Dict, Any
from .base import BaseAgent

class DocumentParserAgent(BaseAgent):
    def __init__(self):
        super().__init__("document_parser")
    
    async def execute(self, text: str, **kwargs) -> Dict[str, Any]:
        """Parse and clean document text, extract sections"""
        prompt = f"""You are a document parser. Your task is to:
1. Clean the text (remove extra whitespace, formatting artifacts)
2. Identify and preserve section headings
3. Organize content into logical sections
4. Return a structured summary

Document text:
{text[:10000]}

Return a JSON response with:
- cleaned_text: the cleaned full text
- sections: list of section objects with title and content
- word_count: total word count
"""
        
        result = await self.generate(prompt)
        
        # Try to parse as JSON, fallback to simple structure
        try:
            import json
            parsed = json.loads(result)
            return {
                "success": True,
                "cleaned_text": parsed.get("cleaned_text", text),
                "sections": parsed.get("sections", []),
                "word_count": parsed.get("word_count", len(text.split()))
            }
        except:
            return {
                "success": True,
                "cleaned_text": text,
                "sections": [],
                "word_count": len(text.split())
            }
