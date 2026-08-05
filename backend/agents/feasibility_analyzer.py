from typing import Dict, Any
from .base import BaseAgent

class FeasibilityAnalyzerAgent(BaseAgent):
    def __init__(self):
        super().__init__("feasibility_analyzer")
    
    async def execute(self, requirements: Dict, **kwargs) -> Dict[str, Any]:
        """Analyze technical feasibility of the project"""
        prompt = f"""You are a technical architect. Evaluate the technical feasibility of this project.

Requirements:
{requirements}

Evaluate and return a JSON object with:
- feasibility_score: number from 0-100
- complexity_level: "Low", "Medium", or "High"
- engineering_risks: list of specific technical risks
- required_skills: list of required engineering skills (backend, frontend, devops, etc.)
- timeline_estimate: "Small" (1-3 months), "Medium" (3-6 months), or "Large" (6+ months)
- suggested_architecture: brief architecture recommendation
- implementation_challenges: list of potential challenges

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
