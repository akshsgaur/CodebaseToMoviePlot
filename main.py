# Enhanced main.py - Educational Epic Plot Generator

from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import aiohttp
import asyncio
import logging
import re
from typing import Dict, List, Optional, Any
import os
from datetime import datetime, timezone
import base64
import json
import hashlib
from pathlib import Path

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="🎬 Educational Epic Movie Plot Generator")

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["GET", "POST"], allow_headers=["*"])

# Configuration
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
GPT_MODEL = os.getenv("GPT_MODEL", "gpt-4")

class EpicPlotRequest(BaseModel):
    owner: str
    repo: str

class EducationalEpicAnalyzer:
    """Educational analyzer focused on understanding large codebases"""
    
    def __init__(self):
        self.github_headers = {"Authorization": f"Bearer {GITHUB_TOKEN}"}
        self.openai_headers = {"Authorization": f"Bearer {OPENAI_API_KEY}", "Content-Type": "application/json"}
        
        # Supabase setup
        self.supabase = None
        if SUPABASE_URL and SUPABASE_KEY:
            try:
                from supabase import create_client
                self.supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
                logger.info("🚀 Supabase connected")
            except Exception as e:
                logger.warning(f"⚠️ Supabase setup failed: {e}")
        
        # AGGRESSIVE settings for large codebases
        self.max_files = 1000  # Process more files
        self.max_file_size = 2000000  # 2MB files
        self.chunk_size = 150  # Larger chunks for better context
        
        logger.info("✅ Educational Epic Analyzer ready!")
    
    async def generate_epic_plot_only(self, owner: str, repo: str) -> str:
        """Generate ONLY the epic plot text - educational focus"""
        
        logger.info(f"🎬 Generating educational epic plot for {owner}/{repo}")
        
        try:
            # Phase 1: Deep repository analysis
            repo_analysis = await self._deep_repo_analysis(owner, repo)
            
            # Phase 2: Code architecture discovery
            code_insights = await self._discover_code_architecture(owner, repo)
            
            # Phase 3: Generate educational plot
            epic_plot = await self._generate_educational_plot(repo_analysis, code_insights)
            
            return epic_plot
            
        except Exception as e:
            logger.error(f"💥 Plot generation failed: {e}")
            raise HTTPException(status_code=500, detail=str(e))
    
    async def _deep_repo_analysis(self, owner: str, repo: str) -> Dict:
        """Deep analysis of repository structure and purpose"""
        
        async with aiohttp.ClientSession() as session:
            # Get repository data
            async with session.get(f"https://api.github.com/repos/{owner}/{repo}", headers=self.github_headers) as response:
                if response.status != 200:
                    raise HTTPException(status_code=404, detail="Repository not found")
                repo_data = await response.json()
            
            # Get README content for context
            readme_content = ""
            try:
                async with session.get(f"https://api.github.com/repos/{owner}/{repo}/readme", headers=self.github_headers) as response:
                    if response.status == 200:
                        readme_data = await response.json()
                        readme_content = base64.b64decode(readme_data["content"]).decode('utf-8', errors='ignore')[:20000]
            except:
                pass
            
            # Get top contributors for story characters
            contributors = []
            try:
                async with session.get(f"https://api.github.com/repos/{owner}/{repo}/contributors?per_page=10", headers=self.github_headers) as response:
                    if response.status == 200:
                        contributors = await response.json()
            except:
                pass
            
            return {
                "basic_info": {
                    "name": repo_data["name"],
                    "full_name": repo_data["full_name"],
                    "description": repo_data.get("description", ""),
                    "language": repo_data.get("language", ""),
                    "stars": repo_data.get("stargazers_count", 0),
                    "forks": repo_data.get("forks_count", 0),
                    "size": repo_data.get("size", 0),
                    "topics": repo_data.get("topics", []),
                    "created_at": repo_data.get("created_at", ""),
                    "homepage": repo_data.get("homepage", "")
                },
                "readme_context": readme_content,
                "contributors": contributors[:5]  # Top 5 contributors
            }
    
    async def _discover_code_architecture(self, owner: str, repo: str) -> Dict:
        """Discover the actual code architecture and patterns"""
        
        # Get comprehensive file tree
        async with aiohttp.ClientSession() as session:
            async with session.get(f"https://api.github.com/repos/{owner}/{repo}/git/trees/HEAD?recursive=1", headers=self.github_headers) as response:
                if response.status != 200:
                    raise Exception("Failed to get file tree")
                tree_data = await response.json()
                all_files = tree_data.get("tree", [])
        
        # Analyze repository structure
        structure_analysis = self._analyze_repository_structure(all_files)
        
        # Get key files for deeper analysis
        key_files = await self._analyze_key_files(owner, repo, all_files)
        
        # Calculate realistic chunk count
        realistic_chunks = self._calculate_realistic_chunks(all_files)
        
        return {
            "total_files": len(all_files),
            "structure": structure_analysis,
            "key_files": key_files,
            "realistic_chunk_count": realistic_chunks,
            "architecture_insights": self._extract_architecture_insights(all_files, key_files)
        }
    
    def _analyze_repository_structure(self, files: List[Dict]) -> Dict:
        """Analyze the high-level structure of the repository"""
        
        directories = {}
        file_types = {}
        
        for file in files:
            if file["type"] == "blob":
                path = file["path"]
                
                # Track directory structure
                parts = path.split('/')
                if len(parts) > 1:
                    top_dir = parts[0]
                    directories[top_dir] = directories.get(top_dir, 0) + 1
                
                # Track file types
                ext = Path(path).suffix.lower()
                if ext:
                    file_types[ext] = file_types.get(ext, 0) + 1
        
        # Find the most important directories (likely the main modules)
        main_dirs = sorted(directories.items(), key=lambda x: x[1], reverse=True)[:10]
        main_file_types = sorted(file_types.items(), key=lambda x: x[1], reverse=True)[:10]
        
        return {
            "main_directories": main_dirs,
            "file_types": main_file_types,
            "total_directories": len(directories),
            "total_file_types": len(file_types)
        }
    
    async def _analyze_key_files(self, owner: str, repo: str, all_files: List[Dict]) -> Dict:
        """Analyze key files to understand the codebase purpose and architecture"""
        
        # Identify key files
        key_file_patterns = [
            r'setup\.py$', r'requirements.*\.txt$', r'pyproject\.toml$',
            r'package\.json$', r'Cargo\.toml$', r'go\.mod$',
            r'README.*', r'CONTRIBUTING.*', r'LICENSE.*',
            r'__init__\.py$', r'main\.py$', r'index\.js$', r'app\.py$',
            r'Makefile$', r'Dockerfile$', r'.*\.yml$', r'.*\.yaml$'
        ]
        
        key_files = []
        for file in all_files:
            if file["type"] == "blob" and file.get("size", 0) < 100000:  # Under 100KB
                for pattern in key_file_patterns:
                    if re.search(pattern, file["path"], re.IGNORECASE):
                        key_files.append(file)
                        break
        
        # Analyze a sample of important files
        file_contents = {}
        async with aiohttp.ClientSession() as session:
            for file in key_files[:15]:  # Analyze top 15 key files
                try:
                    content = await self._get_file_content(session, owner, repo, file["path"])
                    if content:
                        file_contents[file["path"]] = content[:5000]  # First 1000 chars
                except:
                    continue
        
        return {
            "key_files_found": len(key_files),
            "analyzed_files": list(file_contents.keys()),
            "file_contents": file_contents
        }
    
    def _calculate_realistic_chunks(self, all_files: List[Dict]) -> int:
        """Calculate a realistic chunk count based on actual file sizes"""
        
        code_files = [f for f in all_files if f["type"] == "blob" and f.get("size", 0) > 100]
        
        total_chunks = 0
        for file in code_files:
            size = file.get("size", 0)
            # Estimate chunks based on file size (roughly 1 chunk per 500 characters)
            estimated_chunks = max(1, size // 500)
            total_chunks += min(estimated_chunks, 20)  # Cap per file at 20 chunks
        
        return min(total_chunks, 5000)  # Cap total at 5000 chunks
    
    def _extract_architecture_insights(self, all_files: List[Dict], key_files: Dict) -> Dict:
        """Extract insights about the software architecture"""
        
        insights = {
            "project_type": "Unknown",
            "architecture_pattern": "Unknown",
            "main_technologies": [],
            "complexity_indicators": {},
            "educational_focus": []
        }
        
        # Determine project type from structure and files
        file_paths = [f["path"] for f in all_files if f["type"] == "blob"]
        
        # Project type detection
        if any("sklearn" in path or "scikit" in path for path in file_paths):
            insights["project_type"] = "Machine Learning Library"
            insights["educational_focus"] = [
                "Data preprocessing pipelines",
                "Algorithm implementations", 
                "Model validation frameworks",
                "Scientific computing patterns"
            ]
        elif any("react" in path.lower() or "components" in path for path in file_paths):
            insights["project_type"] = "Frontend Framework/Library"
            insights["educational_focus"] = [
                "Component architecture",
                "State management",
                "Virtual DOM implementation",
                "Build system optimization"
            ]
        elif any("server" in path or "api" in path for path in file_paths):
            insights["project_type"] = "Backend Service"
            insights["educational_focus"] = [
                "API design patterns",
                "Database integration",
                "Authentication systems",
                "Scalability patterns"
            ]
        
        # Complexity indicators
        insights["complexity_indicators"] = {
            "total_files": len(all_files),
            "directory_depth": max(len(f["path"].split('/')) for f in all_files if f["type"] == "blob"),
            "estimated_loc": sum(f.get("size", 0) for f in all_files if f["type"] == "blob") // 25,  # Rough estimate
        }
        
        return insights
    
    async def _get_file_content(self, session: aiohttp.ClientSession, owner: str, repo: str, path: str) -> Optional[str]:
        """Get file content from GitHub"""
        try:
            async with session.get(f"https://api.github.com/repos/{owner}/{repo}/contents/{path}", headers=self.github_headers, timeout=aiohttp.ClientTimeout(total=10)) as response:
                if response.status != 200:
                    return None
                data = await response.json()
                if data.get("encoding") == "base64":
                    return base64.b64decode(data["content"]).decode('utf-8', errors='ignore')
        except:
            return None
        return None
    
    async def _generate_educational_plot(self, repo_analysis: Dict, code_insights: Dict) -> str:
        """Generate an educational epic plot that teaches about the codebase"""
        
        if not OPENAI_API_KEY:
            return self._generate_template_educational_plot(repo_analysis, code_insights)
        
        basic_info = repo_analysis["basic_info"]
        structure = code_insights["structure"]
        architecture = code_insights["architecture_insights"]
        chunk_count = code_insights["realistic_chunk_count"]
        
        # Create educational context
        educational_context = f"""
REPOSITORY ANALYSIS:
- Project: {basic_info['name']} ({basic_info['description']})
- Type: {architecture['project_type']}
- Scale: {code_insights['total_files']} files, ~{chunk_count} semantic chunks
- Main directories: {', '.join([d[0] for d in structure['main_directories'][:5]])}
- Technologies: {', '.join([ft[0] for ft in structure['file_types'][:5]])}
- Educational focus: {', '.join(architecture['educational_focus'])}

KEY ARCHITECTURAL INSIGHTS:
{json.dumps(code_insights['key_files']['file_contents'], indent=2)[:1000]}

README CONTEXT:
{repo_analysis['readme_context'][:10000]}
"""

        prompt = f"""Create an EPIC movie plot that serves as an educational guide to understanding the {basic_info['name']} codebase. The plot should:

1. Transform the actual code architecture into compelling story elements

2. Make technical concepts accessible through cinematic metaphors
3. Help someone understand how large codebases like this are organized and function
4. Focus on the educational value - someone should learn about {architecture['project_type']} architecture from this plot

CONTEXT:
{educational_context}

Write a single, flowing epic movie plot 3 long paragraphs that:
- Uses the actual directory structure as story locations
- Transforms the main technologies into character powers/abilities  
- Explains the codebase's purpose through the hero's journey
- Teaches about {architecture['project_type']} development patterns
- IS A CINEMATIC BRILLIANCE, with suspense drama and a twist.

Return ONLY the movie plot text, no JSON, no additional formatting."""

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    "https://api.openai.com/v1/chat/completions",
                    headers=self.openai_headers,
                    json={
                        "model": GPT_MODEL,
                        "messages": [
                            {"role": "system", "content": "You are an expert technical educator who creates epic movie plots that teach software architecture. Always return only the plot text, nothing else."},
                            {"role": "user", "content": prompt}
                        ],
                        "temperature": 0.7,
                        "max_tokens": 1500
                    },
                    timeout=aiohttp.ClientTimeout(total=60)
                ) as response:
                    if response.status == 200:
                        result = await response.json()
                        return result["choices"][0]["message"]["content"].strip()
                    else:
                        logger.error(f"OpenAI API error: {response.status}")
                        return self._generate_template_educational_plot(repo_analysis, code_insights)
        except Exception as e:
            logger.error(f"OpenAI generation failed: {e}")
            return self._generate_template_educational_plot(repo_analysis, code_insights)
    
    def _generate_template_educational_plot(self, repo_analysis: Dict, code_insights: Dict) -> str:
        """Template-based educational plot as fallback"""
        
        basic_info = repo_analysis["basic_info"]
        architecture = code_insights["architecture_insights"]
        chunk_count = code_insights["realistic_chunk_count"]
        main_dirs = [d[0] for d in code_insights["structure"]["main_directories"][:3]]
        
        return f"""**{basic_info['name'].title()}: The Architecture Awakening**

In the vast digital realm of {architecture['project_type']}, a legendary codebase known as {basic_info['name']} exists as a sprawling metropolis of {code_insights['total_files']} interconnected files, each containing fragments of computational wisdom. When a curious developer first encounters this massive system, they discover that the codebase has evolved into {chunk_count} distinct semantic territories, each representing a different aspect of {architecture['project_type']} mastery. The journey begins in the core regions of {', '.join(main_dirs)}, where the fundamental architecture patterns that power the entire system are hidden like ancient artifacts waiting to be understood.

As our hero delves deeper into the codebase, they realize that {basic_info['name']} is not just software, but a living ecosystem where {basic_info['language']} code has evolved sophisticated patterns for {', '.join(architecture['educational_focus'])}. Each of the {chunk_count} semantic chunks reveals crucial insights about how large-scale {architecture['project_type']} systems are designed to handle complexity, maintainability, and scalability. The developer must navigate through intricate module dependencies, understand the elegant abstraction layers, and master the architectural decisions that allow {basic_info['stars']} developers worldwide to contribute effectively to such a massive codebase.

In the climactic revelation, our hero finally comprehends the true genius of {basic_info['name']}'s architecture: how the {chunk_count} semantic components work together to create something greater than the sum of their parts. They discover that the codebase embodies the core principles of {architecture['project_type']} development - modular design, separation of concerns, and extensible frameworks that enable continuous innovation. Through this epic journey, they've not only learned to navigate one of the world's most sophisticated codebases but have gained the architectural wisdom to build and contribute to similar large-scale systems themselves."""

# Initialize analyzer
epic_analyzer = EducationalEpicAnalyzer()

@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Serve the HTML page"""
    try:
        with open("templates/index.html", "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        return HTMLResponse(content="<h1>🎬 Educational Epic Plot Generator</h1><p>HTML file not found!</p>")

@app.post("/api/generate-epic-plot")
async def generate_epic_plot(request: EpicPlotRequest):
    """Generate ONLY the epic plot text"""
    
    if not GITHUB_TOKEN:
        raise HTTPException(status_code=500, detail="GitHub token not configured")
    
    logger.info(f"📚 Educational plot request for {request.owner}/{request.repo}")
    
    try:
        # Return ONLY the plot text
        plot_text = await epic_analyzer.generate_epic_plot_only(request.owner, request.repo)
        
        # Return just the text in a simple format
        return {
            "epic_plot": plot_text,
            "status": "success"
        }
        
    except Exception as e:
        logger.error(f"💥 Educational plot generation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/health")
async def health_check():
    """Health check"""
    return {
        "status": "EDUCATIONAL EPIC MODE READY! 📚🎬",
        "timestamp": datetime.now(timezone.utc),
        "focus": "Educational codebase understanding through epic storytelling"
    }

if __name__ == "__main__":
    import uvicorn
    logger.info("📚 Starting Educational Epic Plot Generator...")
    uvicorn.run(app, host="0.0.0.0", port=8000)