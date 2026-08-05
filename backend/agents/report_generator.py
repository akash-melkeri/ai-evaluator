from typing import Dict, Any
from .base import BaseAgent

class ReportGeneratorAgent(BaseAgent):
    def __init__(self):
        super().__init__("report_generator")
    
    async def execute(self, clarity_analysis: Dict, feasibility_analysis: Dict, ai_analysis: Dict, code_quality_analysis: Dict = None, **kwargs) -> Dict[str, Any]:
        """Generate final evaluation report"""
        
        prompt_parts = [
            "You are a professional technical writer. Generate a comprehensive evaluation report based on these analyses.",
            "",
            "Requirement Clarity Analysis:",
            str(clarity_analysis),
            "",
            "Technical Feasibility Analysis:",
            str(feasibility_analysis),
            "",
            "AI Opportunity Analysis:",
            str(ai_analysis)
        ]
        
        if code_quality_analysis:
            prompt_parts.extend([
                "",
                "Code Quality Analysis:",
                str(code_quality_analysis)
            ])
        
        prompt_parts.extend([
            "",
            "Generate a professional report with the following structure:",
            "",
            "# AI Project Evaluation Report",
            "",
            "## Executive Summary",
            "Brief overview of the project evaluation.",
            "",
            "## Requirement Clarity",
            "- Score: [score]/100",
            "- Major Issues: For each issue, explain WHY it's a problem and provide specific examples from the requirements",
            "- Suggestions for Improvement: For each suggestion, explain WHY it would help and HOW to implement it",
            "- Completeness Assessment: Detailed assessment of what's missing and why it matters",
            "",
            "## Technical Feasibility",
            "- Score: [score]/100",
            "- Complexity Level: Explain WHY this complexity level was assigned",
            "- Engineering Risks: For each risk, explain WHY it's a risk and HOW to mitigate it",
            "- Required Skills: Explain WHY each skill is needed",
            "- Timeline Estimate: Explain the reasoning behind the timeline",
            "- Suggested Architecture: Explain WHY this architecture is recommended",
            "- Implementation Challenges: For each challenge, explain WHY it's challenging and HOW to address it",
            ""
        ])
        
        if code_quality_analysis:
            prompt_parts.extend([
                "## Code Quality",
                "- Overall Score: [score]/100",
                "- Code Organization & Structure: Explain the findings and why they matter",
                "- Code Readability: Explain the findings and why they matter",
                "- Best Practices & Standards: Explain the findings and why they matter",
                "- Security Considerations: Explain the findings and why they matter",
                "- Maintainability: Explain the findings and why they matter",
                "- Performance Considerations: Explain the findings and why they matter",
                "- Specific Issues Found: For each issue, explain WHY it's a problem and HOW to fix it",
                "- Recommendations: For each recommendation, explain WHY it's important and the expected impact",
                ""
            ])
        
        prompt_parts.extend([
            "## AI Opportunities",
            "- Score: [score]/100",
            "- Suggested AI Features: For each feature, explain WHY it's valuable and HOW it would be implemented",
            "- Business Benefits: For each benefit, explain WHY it matters and quantify if possible",
            "- Implementation Complexity: For each feature, explain WHY it has this complexity level",
            "- Productivity Improvement: Explain the reasoning behind the productivity estimate",
            "",
            "## Overall Recommendation",
            "Clear recommendation on whether to proceed with development, with detailed reasoning.",
            "",
            "## Major Risks",
            "For each major risk, explain WHY it's a risk, the potential impact, and HOW to mitigate it.",
            "",
            "## Next Steps",
            "For each next step, explain WHY it's important and WHAT the expected outcome is.",
            "",
            "Format the report in Markdown. Be professional, detailed, and provide thorough explanations for every point."
        ])
        
        prompt = "\n".join(prompt_parts)
        
        result = await self.generate(prompt)
        
        return {
            "success": True,
            "report": result
        }
