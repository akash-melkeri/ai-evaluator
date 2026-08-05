import chromadb
from chromadb.config import Settings
from typing import List, Dict, Any, Optional
import os

class VectorStore:
    def __init__(self, persist_dir: str = None):
        if persist_dir is None:
            persist_dir = os.getenv("CHROMA_PERSIST_DIR", "./chroma_db")
        
        self.client = chromadb.PersistentClient(path=persist_dir)
        self.collection = None
    
    def create_collection(self, name: str):
        """Create or get a collection"""
        self.collection = self.client.get_or_create_collection(name=name)
    
    def add_documents(self, documents: List[str], metadatas: List[Dict] = None, ids: List[str] = None):
        """Add documents to the collection"""
        if self.collection is None:
            raise ValueError("Collection not created. Call create_collection first.")
        
        if ids is None:
            ids = [f"doc_{i}" for i in range(len(documents))]
        
        self.collection.add(
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )
    
    def query(self, query_text: str, n_results: int = 5) -> Dict[str, Any]:
        """Query the collection"""
        if self.collection is None:
            raise ValueError("Collection not created. Call create_collection first.")
        
        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results
        )
        
        return {
            "documents": results["documents"][0] if results["documents"] else [],
            "metadatas": results["metadatas"][0] if results["metadatas"] else [],
            "distances": results["distances"][0] if results["distances"] else []
        }
    
    def delete_collection(self, name: str):
        """Delete a collection"""
        self.client.delete_collection(name=name)
