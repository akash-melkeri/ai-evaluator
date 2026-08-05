from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional, List
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database import (
    create_project,
    get_projects,
    get_project,
    update_project,
    delete_project,
    create_document,
    get_documents,
    get_document,
    delete_document,
    create_evaluation,
    get_evaluations,
    get_evaluation,
    delete_evaluation
)

router = APIRouter(prefix="/projects", tags=["projects"])

# Project models
class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None

class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None

class DocumentCreate(BaseModel):
    project_id: int
    filename: str
    content: str
    parsed_text: Optional[str] = None

class EvaluationCreate(BaseModel):
    project_id: int
    document_id: int
    clarity_analysis: Dict[str, Any]
    feasibility_analysis: Dict[str, Any]
    ai_analysis: Dict[str, Any]
    report: str
    code_quality_analysis: Optional[Dict[str, Any]] = None

# Project endpoints
@router.post("")
async def create_new_project(project: ProjectCreate) -> Dict[str, Any]:
    """Create a new project"""
    try:
        project_id = create_project(project.name, project.description)
        return {"success": True, "project_id": project_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("")
async def list_projects() -> Dict[str, Any]:
    """List all projects"""
    try:
        projects = get_projects()
        return {"success": True, "projects": projects}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{project_id}")
async def get_project_by_id(project_id: int) -> Dict[str, Any]:
    """Get a specific project"""
    try:
        project = get_project(project_id)
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        return {"success": True, "project": project}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/{project_id}")
async def update_project_by_id(project_id: int, project: ProjectUpdate) -> Dict[str, Any]:
    """Update a project"""
    try:
        success = update_project(project_id, project.name, project.description)
        if not success:
            raise HTTPException(status_code=404, detail="Project not found")
        return {"success": True}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/{project_id}")
async def delete_project_by_id(project_id: int) -> Dict[str, Any]:
    """Delete a project"""
    try:
        success = delete_project(project_id)
        if not success:
            raise HTTPException(status_code=404, detail="Project not found")
        return {"success": True}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Document endpoints
@router.post("/{project_id}/documents")
async def create_new_document(document: DocumentCreate) -> Dict[str, Any]:
    """Create a new document for a project"""
    try:
        document_id = create_document(document.project_id, document.filename, document.content, document.parsed_text)
        return {"success": True, "document_id": document_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{project_id}/documents")
async def list_documents(project_id: int) -> Dict[str, Any]:
    """List all documents for a project"""
    try:
        documents = get_documents(project_id)
        return {"success": True, "documents": documents}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/documents/{document_id}")
async def get_document_by_id(document_id: int) -> Dict[str, Any]:
    """Get a specific document"""
    try:
        document = get_document(document_id)
        if not document:
            raise HTTPException(status_code=404, detail="Document not found")
        return {"success": True, "document": document}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/documents/{document_id}")
async def delete_document_by_id(document_id: int) -> Dict[str, Any]:
    """Delete a document"""
    try:
        success = delete_document(document_id)
        if not success:
            raise HTTPException(status_code=404, detail="Document not found")
        return {"success": True}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Evaluation endpoints
@router.post("/{project_id}/evaluations")
async def create_new_evaluation(project_id: int, evaluation: EvaluationCreate) -> Dict[str, Any]:
    """Create a new evaluation for a project"""
    try:
        evaluation_id = create_evaluation(
            evaluation.project_id,
            evaluation.document_id,
            evaluation.clarity_analysis,
            evaluation.feasibility_analysis,
            evaluation.ai_analysis,
            evaluation.report,
            evaluation.code_quality_analysis
        )
        return {"success": True, "evaluation_id": evaluation_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{project_id}/evaluations")
async def list_evaluations(project_id: int) -> Dict[str, Any]:
    """List all evaluations for a project"""
    try:
        evaluations = get_evaluations(project_id)
        return {"success": True, "evaluations": evaluations}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/evaluations/{evaluation_id}")
async def get_evaluation_by_id(evaluation_id: int) -> Dict[str, Any]:
    """Get a specific evaluation"""
    try:
        evaluation = get_evaluation(evaluation_id)
        if not evaluation:
            raise HTTPException(status_code=404, detail="Evaluation not found")
        return {"success": True, "evaluation": evaluation}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/evaluations/{evaluation_id}")
async def delete_evaluation_by_id(evaluation_id: int) -> Dict[str, Any]:
    """Delete an evaluation"""
    try:
        success = delete_evaluation(evaluation_id)
        if not success:
            raise HTTPException(status_code=404, detail="Evaluation not found")
        return {"success": True}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
