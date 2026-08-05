from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agents.document_parser import DocumentParserAgent
from agents.requirement_extractor import RequirementExtractorAgent
from agents.clarity_analyzer import ClarityAnalyzerAgent
from agents.feasibility_analyzer import FeasibilityAnalyzerAgent
from agents.ai_opportunity_analyzer import AIOpportunityAnalyzerAgent
from agents.code_quality_analyzer import CodeQualityAnalyzerAgent
from agents.report_generator import ReportGeneratorAgent
from rag import VectorStore, EmbeddingGenerator

router = APIRouter(prefix="/evaluate", tags=["evaluate"])

class EvaluateRequest(BaseModel):
    text: str
    company_context: Optional[str] = None
    code_files: Optional[Dict[str, str]] = None

class EvaluateWithCompanyContextRequest(BaseModel):
    text: str
    company_documents: list[str]

@router.post("/project")
async def evaluate_project(request: EvaluateRequest) -> Dict[str, Any]:
    """Evaluate a project document"""
    try:
        print(f"[DEBUG] Starting evaluation with text length: {len(request.text)}")
        
        # Step 1: Parse document
        print("[DEBUG] Step 1: Parsing document...")
        parser_agent = DocumentParserAgent()
        parsed = await parser_agent.execute(text=request.text)
        print(f"[DEBUG] Parsed: {parsed}")
        
        # Step 2: Extract requirements
        print("[DEBUG] Step 2: Extracting requirements...")
        extractor_agent = RequirementExtractorAgent()
        requirements = await extractor_agent.execute(text=request.text)
        print(f"[DEBUG] Requirements: {requirements}")
        
        if not requirements.get("success"):
            return {"success": False, "error": requirements.get("error")}
        
        req_data = requirements["requirements"]
        
        # Step 3: Analyze clarity
        print("[DEBUG] Step 3: Analyzing clarity...")
        clarity_agent = ClarityAnalyzerAgent()
        clarity_analysis = await clarity_agent.execute(requirements=req_data)
        print(f"[DEBUG] Clarity analysis: {clarity_analysis}")
        
        # Step 4: Analyze feasibility
        print("[DEBUG] Step 4: Analyzing feasibility...")
        feasibility_agent = FeasibilityAnalyzerAgent()
        feasibility_analysis = await feasibility_agent.execute(requirements=req_data)
        print(f"[DEBUG] Feasibility analysis: {feasibility_analysis}")
        
        # Step 5: Analyze AI opportunities
        print("[DEBUG] Step 5: Analyzing AI opportunities...")
        ai_agent = AIOpportunityAnalyzerAgent()
        ai_analysis = await ai_agent.execute(requirements=req_data)
        print(f"[DEBUG] AI analysis: {ai_analysis}")
        
        # Step 6: Analyze code quality (if code files provided)
        code_quality_analysis = None
        if request.code_files:
            print("[DEBUG] Step 6: Analyzing code quality...")
            code_quality_agent = CodeQualityAnalyzerAgent()
            code_quality_analysis = await code_quality_agent.execute(code_files=request.code_files)
            print(f"[DEBUG] Code quality analysis: {code_quality_analysis}")
        
        # Step 7: Generate report
        print("[DEBUG] Step 7: Generating report...")
        report_agent = ReportGeneratorAgent()
        report = await report_agent.execute(
            clarity_analysis=clarity_analysis,
            feasibility_analysis=feasibility_analysis,
            ai_analysis=ai_analysis,
            code_quality_analysis=code_quality_analysis
        )
        print(f"[DEBUG] Report generated")
        
        return {
            "success": True,
            "parsed": parsed,
            "requirements": req_data,
            "clarity_analysis": clarity_analysis,
            "feasibility_analysis": feasibility_analysis,
            "ai_analysis": ai_analysis,
            "code_quality_analysis": code_quality_analysis,
            "report": report["report"]
        }
        
    except Exception as e:
        import traceback
        print(f"[ERROR] Evaluation failed: {str(e)}")
        print(f"[ERROR] Traceback: {traceback.format_exc()}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/project-with-rag")
async def evaluate_project_with_rag(request: EvaluateWithCompanyContextRequest) -> Dict[str, Any]:
    """Evaluate a project document with RAG context from company documents"""
    try:
        # Initialize vector store and embeddings
        vector_store = VectorStore()
        vector_store.create_collection("company_docs")
        embedding_generator = EmbeddingGenerator()
        
        # Add company documents to vector store
        company_docs = request.company_documents
        embeddings = await embedding_generator.generate_embeddings(company_docs)
        
        # For simplicity, we'll add documents directly (ChromaDB handles embeddings internally)
        vector_store.add_documents(company_docs)
        
        # Step 1: Parse document
        parser_agent = DocumentParserAgent()
        parsed = await parser_agent.execute(text=request.text)
        
        # Step 2: Extract requirements
        extractor_agent = RequirementExtractorAgent()
        requirements = await extractor_agent.execute(text=request.text)
        
        if not requirements.get("success"):
            return {"success": False, "error": requirements.get("error")}
        
        req_data = requirements["requirements"]
        
        # Step 3: Retrieve relevant context for each analysis
        clarity_query = "requirements clarity completeness ambiguity"
        clarity_context = vector_store.query(clarity_query, n_results=3)
        
        feasibility_query = "technical feasibility architecture risks"
        feasibility_context = vector_store.query(feasibility_query, n_results=3)
        
        ai_query = "AI opportunities automation features"
        ai_context = vector_store.query(ai_query, n_results=3)
        
        # Step 4: Analyze clarity with context
        clarity_agent = ClarityAnalyzerAgent()
        clarity_analysis = await clarity_agent.execute(requirements=req_data)
        
        # Step 5: Analyze feasibility with context
        feasibility_agent = FeasibilityAnalyzerAgent()
        feasibility_analysis = await feasibility_agent.execute(requirements=req_data)
        
        # Step 6: Analyze AI opportunities with context
        ai_agent = AIOpportunityAnalyzerAgent()
        ai_analysis = await ai_agent.execute(requirements=req_data)
        
        # Step 7: Generate report
        report_agent = ReportGeneratorAgent()
        report = await report_agent.execute(
            clarity_analysis=clarity_analysis,
            feasibility_analysis=feasibility_analysis,
            ai_analysis=ai_analysis
        )
        
        return {
            "success": True,
            "parsed": parsed,
            "requirements": req_data,
            "clarity_analysis": clarity_analysis,
            "feasibility_analysis": feasibility_analysis,
            "ai_analysis": ai_analysis,
            "report": report["report"],
            "context_used": {
                "clarity": len(clarity_context["documents"]),
                "feasibility": len(feasibility_context["documents"]),
                "ai": len(ai_context["documents"])
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
