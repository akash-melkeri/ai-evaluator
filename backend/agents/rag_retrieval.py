from typing import Dict, Any, List
from .base import BaseAgent

class RAGRetrievalAgent(BaseAgent):
    def __init__(self):
        super().__init__("rag_retrieval")
    
    async def execute(self, query: str, context_chunks: List[str], **kwargs) -> Dict[str, Any]:
        """Use retrieved context to answer query about requirements"""
        context_text = "\n\n---\n\n".join(context_chunks)
        
        prompt = f"""You are a technical analyst. Use the provided context to answer the query about the project requirements.

Context from company documents:
{context_text}

Query:
{query}

Provide a detailed answer based ONLY on the context. If the context doesn't contain relevant information, state that clearly.
"""
        
        result = await self.generate(prompt)
        
        return {
            "success": True,
            "answer": result,
            "context_used": len(context_chunks)
        }
