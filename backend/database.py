import sqlite3
from datetime import datetime
from typing import List, Dict, Any, Optional
import json
import os

DATABASE_PATH = os.path.join(os.path.dirname(__file__), "ai_evaluator.db")

def get_db_connection():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Projects table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Documents table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            filename TEXT NOT NULL,
            content TEXT NOT NULL,
            parsed_text TEXT,
            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects (id) ON DELETE CASCADE
        )
    ''')
    
    # Evaluations table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS evaluations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            document_id INTEGER NOT NULL,
            clarity_analysis TEXT,
            feasibility_analysis TEXT,
            ai_analysis TEXT,
            code_quality_analysis TEXT,
            report TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects (id) ON DELETE CASCADE,
            FOREIGN KEY (document_id) REFERENCES documents (id) ON DELETE CASCADE
        )
    ''')
    
    conn.commit()
    conn.close()

# Project operations
def create_project(name: str, description: str = None) -> int:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO projects (name, description) VALUES (?, ?)',
        (name, description)
    )
    project_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return project_id

def get_projects() -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM projects ORDER BY created_at DESC')
    projects = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return projects

def get_project(project_id: int) -> Optional[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM projects WHERE id = ?', (project_id,))
    project = cursor.fetchone()
    conn.close()
    return dict(project) if project else None

def update_project(project_id: int, name: str = None, description: str = None) -> bool:
    conn = get_db_connection()
    cursor = conn.cursor()
    
    updates = []
    params = []
    
    if name:
        updates.append('name = ?')
        params.append(name)
    if description is not None:
        updates.append('description = ?')
        params.append(description)
    
    if updates:
        updates.append('updated_at = CURRENT_TIMESTAMP')
        params.append(project_id)
        cursor.execute(
            f'UPDATE projects SET {", ".join(updates)} WHERE id = ?',
            params
        )
        conn.commit()
        conn.close()
        return True
    
    conn.close()
    return False

def delete_project(project_id: int) -> bool:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM projects WHERE id = ?', (project_id,))
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

# Document operations
def create_document(project_id: int, filename: str, content: str, parsed_text: str = None) -> int:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO documents (project_id, filename, content, parsed_text) VALUES (?, ?, ?, ?)',
        (project_id, filename, content, parsed_text)
    )
    document_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return document_id

def get_documents(project_id: int) -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM documents WHERE project_id = ? ORDER BY uploaded_at DESC', (project_id,))
    documents = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return documents

def get_document(document_id: int) -> Optional[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM documents WHERE id = ?', (document_id,))
    document = cursor.fetchone()
    conn.close()
    return dict(document) if document else None

def delete_document(document_id: int) -> bool:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM documents WHERE id = ?', (document_id,))
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

# Evaluation operations
def create_evaluation(
    project_id: int,
    document_id: int,
    clarity_analysis: Dict[str, Any],
    feasibility_analysis: Dict[str, Any],
    ai_analysis: Dict[str, Any],
    report: str,
    code_quality_analysis: Dict[str, Any] = None
) -> int:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        '''INSERT INTO evaluations 
           (project_id, document_id, clarity_analysis, feasibility_analysis, ai_analysis, code_quality_analysis, report) 
           VALUES (?, ?, ?, ?, ?, ?, ?)''',
        (
            project_id,
            document_id,
            json.dumps(clarity_analysis),
            json.dumps(feasibility_analysis),
            json.dumps(ai_analysis),
            json.dumps(code_quality_analysis) if code_quality_analysis else None,
            report
        )
    )
    evaluation_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return evaluation_id

def get_evaluations(project_id: int) -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM evaluations WHERE project_id = ? ORDER BY created_at DESC', (project_id,))
    evaluations = []
    for row in cursor.fetchall():
        eval_dict = dict(row)
        eval_dict['clarity_analysis'] = json.loads(eval_dict['clarity_analysis']) if eval_dict['clarity_analysis'] else None
        eval_dict['feasibility_analysis'] = json.loads(eval_dict['feasibility_analysis']) if eval_dict['feasibility_analysis'] else None
        eval_dict['ai_analysis'] = json.loads(eval_dict['ai_analysis']) if eval_dict['ai_analysis'] else None
        eval_dict['code_quality_analysis'] = json.loads(eval_dict['code_quality_analysis']) if eval_dict['code_quality_analysis'] else None
        evaluations.append(eval_dict)
    conn.close()
    return evaluations

def get_evaluation(evaluation_id: int) -> Optional[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM evaluations WHERE id = ?', (evaluation_id,))
    evaluation = cursor.fetchone()
    conn.close()
    if evaluation:
        eval_dict = dict(evaluation)
        eval_dict['clarity_analysis'] = json.loads(eval_dict['clarity_analysis']) if eval_dict['clarity_analysis'] else None
        eval_dict['feasibility_analysis'] = json.loads(eval_dict['feasibility_analysis']) if eval_dict['feasibility_analysis'] else None
        eval_dict['ai_analysis'] = json.loads(eval_dict['ai_analysis']) if eval_dict['ai_analysis'] else None
        return eval_dict
    return None

def delete_evaluation(evaluation_id: int) -> bool:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM evaluations WHERE id = ?', (evaluation_id,))
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

# Initialize database on import
init_db()
