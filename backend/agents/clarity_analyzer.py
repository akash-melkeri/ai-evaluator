from typing import Dict, Any
from .base import BaseAgent

class ClarityAnalyzerAgent(BaseAgent):
    def __init__(self):
        super().__init__("clarity_analyzer")
    
    async def execute(self, requirements: Dict, **kwargs) -> Dict[str, Any]:
        """Analyze requirement clarity and completeness"""
        prompt = f"""You are a requirements quality analyst. Evaluate the clarity and completeness of these requirements.

Requirements:
{requirements}

Evaluate and return a JSON object with:
- clarity_score: number from 0-100
- issues: list of specific issues found (missing requirements, ambiguous statements, contradictions)
- suggestions: list of concrete suggestions for improvement
- completeness_assessment: brief assessment of what's missing

Focus on:
- Requirement completeness
- Ambiguous requirements
- Missing information
- Conflicting statements
- Acceptance criteria quality
- Functional vs Non-functional coverage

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
