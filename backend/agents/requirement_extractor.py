from typing import Dict, Any
from .base import BaseAgent

class RequirementExtractorAgent(BaseAgent):
    def __init__(self):
        super().__init__("requirement_extractor")
    
    async def execute(self, text: str, **kwargs) -> Dict[str, Any]:
        """Extract structured requirements from document"""
        prompt = f"""You are a requirements analyst. Extract structured information from this requirement document.

Document text:
{text[:15000]}

Extract and return a JSON object with these fields:
- functional_requirements: list of functional requirements
- non_functional_requirements: list of non-functional requirements  
- user_roles: list of user roles identified
- features: list of features described
- constraints: list of constraints/limitations
- assumptions: list of assumptions made
- risks: list of potential risks
- acceptance_criteria: list of acceptance criteria

Each item should be a concise string. Return valid JSON only, no markdown.
"""
        
        result = await self.generate(prompt)
        
        try:
            import json
            # Clean up the response if it has markdown code blocks
            if "```json" in result:
                result = result.split("```json")[1].split("```")[0].strip()
            elif "```" in result:
                result = result.split("```")[1].split("```")[0].strip()
            
            parsed = json.loads(result)
            return {
                "success": True,
                "requirements": parsed
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "raw_response": result
            }
