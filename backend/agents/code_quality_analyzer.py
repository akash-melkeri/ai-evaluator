from typing import Dict, Any
from .base import BaseAgent

class CodeQualityAnalyzerAgent(BaseAgent):
    def __init__(self):
        super().__init__("code_quality_analyzer")
    
    async def execute(self, code_files: Dict[str, str], **kwargs) -> Dict[str, Any]:
        """Analyze code quality from repository code files"""
        
        # Prepare code content for analysis
        code_content = ""
        for file_path, content in code_files.items():
            code_content += f"\n### {file_path}\n```\n{content}\n```\n"
        
        prompt = f"""You are a senior software engineer and code quality expert. Analyze the code quality of this repository based on the provided code files.

Code Files:
{code_content}

Provide a comprehensive code quality analysis with the following structure:

1. Overall Code Quality Score (0-100)
2. Code Organization & Structure
   - Module organization
   - File structure
   - Naming conventions
   - Code modularity

3. Code Readability
   - Code clarity
   - Comments and documentation
   - Variable/function naming
   - Code complexity

4. Best Practices & Standards
   - Adherence to language-specific best practices
   - Design patterns usage
   - Error handling
   - Code duplication

5. Security Considerations
   - Potential security vulnerabilities
   - Input validation
   - Data handling
   - Authentication/authorization patterns

6. Maintainability
   - Code complexity
   - Test coverage indicators
   - Configuration management
   - Dependency management

7. Performance Considerations
   - Algorithm efficiency
   - Resource usage
   - Database queries (if applicable)
   - Caching strategies

8. Specific Issues Found
   - List specific code quality issues with file references
   - Severity levels (Critical, High, Medium, Low)
   - Suggested fixes

9. Recommendations
   - Prioritized recommendations for improvement
   - Quick wins vs long-term improvements
   - Tools or frameworks that could help

Format your response as JSON with this structure:
{{
    "success": true,
    "analysis": {{
        "overall_score": number,
        "organization": {{
            "score": number,
            "findings": ["finding1", "finding2"],
            "issues": ["issue1", "issue2"]
        }},
        "readability": {{
            "score": number,
            "findings": ["finding1", "finding2"],
            "issues": ["issue1", "issue2"]
        }},
        "best_practices": {{
            "score": number,
            "findings": ["finding1", "finding2"],
            "issues": ["issue1", "issue2"]
        }},
        "security": {{
            "score": number,
            "findings": ["finding1", "finding2"],
            "issues": ["issue1", "issue2"]
        }},
        "maintainability": {{
            "score": number,
            "findings": ["finding1", "finding2"],
            "issues": ["issue1", "issue2"]
        }},
        "performance": {{
            "score": number,
            "findings": ["finding1", "finding2"],
            "issues": ["issue1", "issue2"]
        }},
        "specific_issues": [
            {{
                "file": "path/to/file",
                "issue": "description",
                "severity": "Critical|High|Medium|Low",
                "suggestion": "how to fix"
            }}
        ],
        "recommendations": [
            {{
                "priority": "High|Medium|Low",
                "recommendation": "description",
                "impact": "expected benefit"
            }}
        ]
    }}
}}
"""
        
        result = await self.generate(prompt)
        
        return {
            "success": True,
            "analysis": result
        }
