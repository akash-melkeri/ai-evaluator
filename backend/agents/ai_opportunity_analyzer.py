from typing import Dict, Any
from .base import BaseAgent

class AIOpportunityAnalyzerAgent(BaseAgent):
    def __init__(self):
        super().__init__("ai_opportunity_analyzer")
    
    async def execute(self, requirements: Dict, **kwargs) -> Dict[str, Any]:
        """Analyze AI opportunities in the project"""
        prompt = f"""You are an AI consultant. Identify opportunities for AI integration in this project.

Requirements:
{requirements}

Analyze and return a JSON object with:
- ai_opportunity_score: number from 0-100
- suggested_ai_features: list of AI features that could be added (chatbot, semantic search, recommendation engine, OCR, etc.)
- business_benefits: list of expected business benefits for each feature
- implementation_complexity: list of complexity levels for each feature
- productivity_improvement: estimated productivity improvement (percentage or description)

For each feature, include:
- Why AI helps
- Expected impact
- Implementation complexity

Return valid JSON only, no markdown.
"""
        
        result = await self.generate(prompt)
        
        try:
            import json
            if "```json" in result:
                result = result.split("```json")[1].split("```")[0].strip()
            elif "```" in result:
                result = result.split("```")[1].split("```")[0].strip()
            
            parsed = json.loads(result)
            return {
                "success": True,
                "analysis": parsed
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "raw_response": result
            }
