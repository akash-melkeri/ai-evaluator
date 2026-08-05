import os
import shutil
import subprocess
from typing import List, Optional
import tempfile

class GitHandler:
    """Handle git repository operations"""
    
    def __init__(self):
        self.temp_dir = tempfile.mkdtemp(prefix="ai_evaluator_repo_")
    
    def clone_repository(self, repo_url: str, branch: str = "main") -> str:
        """
        Clone a git repository to a temporary directory
        
        Args:
            repo_url: URL of the git repository
            branch: Branch to clone (default: main)
            
        Returns:
            Path to the cloned repository
            
        Raises:
            subprocess.CalledProcessError: If git clone fails
        """
        try:
            repo_name = repo_url.split('/')[-1].replace('.git', '')
            repo_path = os.path.join(self.temp_dir, repo_name)
            
            # Clone the repository
            subprocess.run(
                ['git', 'clone', '--depth', '1', '--branch', branch, repo_url, repo_path],
                check=True,
                capture_output=True,
                text=True
            )
            
            return repo_path
        except subprocess.CalledProcessError as e:
            raise Exception(f"Failed to clone repository: {e.stderr}")
    
    def get_repository_files(self, repo_path: str, extensions: List[str] = None) -> List[str]:
        """
        Get all files in the repository with specified extensions
        
        Args:
            repo_path: Path to the repository
            extensions: List of file extensions to include (e.g., ['.py', '.js', '.md'])
                       If None, includes all files
                        
        Returns:
            List of file paths relative to repository root
        """
        files = []
        
        for root, dirs, filenames in os.walk(repo_path):
            # Skip hidden directories and common build/cache directories
            dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['node_modules', '__pycache__', 'venv', 'env', 'dist', 'build']]
            
            for filename in filenames:
                if not filename.startswith('.'):
                    file_path = os.path.join(root, filename)
                    rel_path = os.path.relpath(file_path, repo_path)
                    
                    if extensions is None or any(filename.endswith(ext) for ext in extensions):
                        files.append(rel_path)
        
        return files
    
    def read_file(self, repo_path: str, file_path: str) -> str:
        """
        Read a file from the repository
        
        Args:
            repo_path: Path to the repository
            file_path: Relative path to the file
            
        Returns:
            File content as string
        """
        full_path = os.path.join(repo_path, file_path)
        with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    
    def cleanup(self):
        """Remove the temporary directory"""
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)
    
    def __del__(self):
        """Cleanup on deletion"""
        self.cleanup()
