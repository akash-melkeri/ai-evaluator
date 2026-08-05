import os
from typing import List, Dict, Any
from .git_handler import GitHandler

class RepoParser:
    """Parse git repository to extract code and documentation"""
    
    def __init__(self, repo_url: str, branch: str = "main"):
        self.git_handler = GitHandler()
        self.repo_url = repo_url
        self.branch = branch
        self.repo_path = None
    
    def parse(self) -> Dict[str, Any]:
        """
        Parse the repository and extract relevant information
        
        Returns:
            Dictionary containing:
            - files: List of all files found
            - code_files: Content of code files
            - docs_files: Content of documentation files
            - structure: Repository structure
        """
        try:
            # Clone repository
            self.repo_path = self.git_handler.clone_repository(self.repo_url, self.branch)
            
            # Get all files
            all_files = self.git_handler.get_repository_files(self.repo_path)
            
            # Separate code and documentation files
            code_extensions = ['.py', '.js', '.ts', '.jsx', '.tsx', '.java', '.go', '.rs', '.cpp', '.c', '.h', '.cs', '.php', '.rb', '.swift', '.kt']
            doc_extensions = ['.md', '.txt', '.rst', '.adoc', '.json', '.yaml', '.yml', '.toml', '.ini', '.cfg']
            
            code_files = [f for f in all_files if any(f.endswith(ext) for ext in code_extensions)]
            doc_files = [f for f in all_files if any(f.endswith(ext) for ext in doc_extensions)]
            
            # Read code files (limit to prevent overwhelming the AI)
            code_content = {}
            for file_path in code_files[:50]:  # Limit to 50 code files
                try:
                    content = self.git_handler.read_file(self.repo_path, file_path)
                    # Skip very large files
                    if len(content) < 10000:  # 10KB limit
                        code_content[file_path] = content
                except Exception as e:
                    print(f"Error reading {file_path}: {e}")
            
            # Read documentation files
            doc_content = {}
            for file_path in doc_files[:20]:  # Limit to 20 doc files
                try:
                    content = self.git_handler.read_file(self.repo_path, file_path)
                    doc_content[file_path] = content
                except Exception as e:
                    print(f"Error reading {file_path}: {e}")
            
            # Get repository structure
            structure = self._get_structure(all_files)
            
            return {
                'files': all_files,
                'code_files': code_content,
                'docs_files': doc_content,
                'structure': structure,
                'total_files': len(all_files),
                'code_file_count': len(code_files),
                'doc_file_count': len(doc_files)
            }
            
        finally:
            self.git_handler.cleanup()
    
    def _get_structure(self, files: List[str]) -> str:
        """
        Generate a text representation of the repository structure
        
        Args:
            files: List of file paths
            
        Returns:
            String representation of the directory structure
        """
        structure = {}
        for file_path in files:
            parts = file_path.split(os.sep)
            current = structure
            for part in parts[:-1]:
                if part not in current:
                    current[part] = {}
                current = current[part]
            current[parts[-1]] = None
        
        def dict_to_tree(d, indent=0):
            result = []
            for key, value in sorted(d.items()):
                if value is None:
                    result.append('  ' * indent + key)
                else:
                    result.append('  ' * indent + key + '/')
                    result.extend(dict_to_tree(value, indent + 1))
            return result
        
        return '\n'.join(dict_to_tree(structure))
    
    def get_combined_text(self, parsed_data: Dict[str, Any]) -> str:
        """
        Combine all extracted content into a single text for AI evaluation
        
        Args:
            parsed_data: Data from parse() method
            
        Returns:
            Combined text with structure, documentation, and code
        """
        text_parts = []
        
        # Add repository structure
        text_parts.append("# Repository Structure\n")
        text_parts.append(parsed_data['structure'])
        text_parts.append("\n\n")
        
        # Add documentation files
        text_parts.append("# Documentation\n")
        for file_path, content in parsed_data['docs_files'].items():
            text_parts.append(f"\n## {file_path}\n")
            text_parts.append(content)
            text_parts.append("\n")
        text_parts.append("\n")
        
        # Add code files (sample)
        text_parts.append("# Code Files (Sample)\n")
        for file_path, content in list(parsed_data['code_files'].items())[:20]:  # Limit to 20 files
            text_parts.append(f"\n## {file_path}\n")
            text_parts.append(content)
            text_parts.append("\n")
        
        return ''.join(text_parts)
