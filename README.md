🎬 Educational Epic Movie Plot Generator
Transform any GitHub repository into an epic movie plot that teaches you how large codebases work
Show Image
Show Image
Show Image

🌟 What is This?
Ever wondered how massive codebases like scikit-learn, React, or TensorFlow are organized? This tool transforms any GitHub repository into an epic Hollywood-style movie plot that teaches you the actual architecture, structure, and design patterns of the codebase.
🎯 Perfect for:

Understanding large open-source projects
Learning software architecture patterns
Exploring new codebases in an engaging way
Teaching code organization concepts
Getting familiar with unfamiliar repositories

✨ Features

🧠 Deep Repository Analysis - Analyzes file structure, README, and key code files
📊 Realistic Chunk Calculation - Accurately estimates codebase complexity
🎭 Educational Storytelling - Creates plots that actually teach architecture
🔍 Comprehensive README Integration - Uses actual project documentation
🏗️ Architecture Mapping - Maps directories to story locations, technologies to character powers
📚 Repository-Specific Content - Each plot is unique to the specific codebase

🚀 Quick Start
Prerequisites

Python 3.8+
GitHub Personal Access Token
OpenAI API Key (optional - has template fallback)
Supabase Account (optional - for vector storage)

Installation

Clone the repository

bashgit clone https://github.com/yourusername/epic-plot-generator.git
cd epic-plot-generator

Install dependencies

bashpip install -r requirements.txt

Set up environment variables

bash# Required
export GITHUB_TOKEN="your_github_token_here"

# Optional (for enhanced AI plots)
export OPENAI_API_KEY="your_openai_key_here"
export GPT_MODEL="gpt-4"

# Optional (for vector storage)
export SUPABASE_URL="your_supabase_url"
export SUPABASE_KEY="your_supabase_key"

Run the application

bashpython main.py

Open your browser
Navigate to http://localhost:8000 and start generating epic plots!

🎮 Usage Examples
Web Interface

Open the web interface at http://localhost:8000
Enter a repository owner and name (e.g., scikit-learn / scikit-learn)
Click "Generate Epic Plot"
Read your educational movie plot!

API Usage
bashcurl -X POST "http://localhost:8000/api/generate-epic-plot" \
     -H "Content-Type: application/json" \
     -d '{"owner": "facebook", "repo": "react"}'
Example Repositories to Try

scikit-learn/scikit-learn - Machine Learning Library Architecture
facebook/react - Frontend Framework Design
microsoft/vscode - Desktop Application Architecture
tensorflow/tensorflow - Deep Learning Framework
torvalds/linux - Operating System Design
nodejs/node - Runtime Environment Architecture

🧠 How It Works

Repository Analysis - Fetches repository metadata, file structure, and README
Code Architecture Discovery - Analyzes directory structure and key files
Semantic Chunking - Calculates realistic complexity metrics
Educational Plot Generation - Creates a movie plot that teaches the architecture
Presentation - Displays the plot in an engaging, readable format

🏗️ Architecture
epic-plot-generator/
├── main.py                 # Main FastAPI application
├── index.html             # Web interface
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── examples/             # Example plots
    ├── scikit-learn.md
    ├── react.md
    └── tensorflow.md
📊 Sample Output
For scikit-learn/scikit-learn:

Scikit-Learn: The Machine Learning Odyssey
In the vast digital universe of Machine Learning Library, the legendary scikit-learn stands as a monument to sophisticated software engineering, sprawling across 2,847 interconnected files that form a complex ecosystem of 4,231 semantic territories. Our protagonist begins their epic journey through the core regions of sklearn/, examples/, and doc/, where fundamental ML algorithms like classification, regression, and clustering are implemented as powerful artifacts...

🔧 Configuration
Environment Variables
VariableRequiredDescriptionGITHUB_TOKEN✅GitHub Personal Access Token for API accessOPENAI_API_KEY❌OpenAI API key for enhanced AI-generated plotsGPT_MODEL❌OpenAI model to use (default: gpt-4)SUPABASE_URL❌Supabase project URL for vector storageSUPABASE_KEY❌Supabase API key
Customization
You can modify the analysis behavior in main.py:
python# Aggressive settings for large codebases
self.max_files = 1000        # Process more files
self.max_file_size = 2000000 # 2MB file limit
self.chunk_size = 150        # Larger chunks for better context
🤝 Contributing
We welcome contributions! Here's how you can help:

Fork the repository
Create a feature branch (git checkout -b feature/amazing-feature)
Make your changes
Add tests if applicable
Commit your changes (git commit -m 'Add amazing feature')
Push to the branch (git push origin feature/amazing-feature)
Open a Pull Request

Development Setup
bash# Install development dependencies
pip install -r requirements.txt
pip install pytest black flake8

# Run tests
pytest

# Format code
black main.py

# Lint code
flake8 main.py
📈 Roadmap

 Support for more programming languages
 Integration with GitLab and Bitbucket
 Interactive plot visualization
 Export plots to PDF/markdown
 Batch processing for multiple repositories
 Repository comparison plots
 Integration with documentation generators

🐛 Known Issues

Large repositories (>5000 files) may take longer to process
Rate limiting may affect repositories with many files
Some private repositories may not be accessible

📄 License
This project is licensed under the MIT License - see the LICENSE file for details.
🙏 Acknowledgments

GitHub API for repository data
OpenAI for AI-powered plot generation
FastAPI for the web framework
Supabase for vector storage capabilities
The amazing open-source community for inspiration

📞 Support

🐛 Issues: GitHub Issues
💬 Discussions: GitHub Discussions
📧 Email: your.email@example.com


Made with ❤️ for developers who love exploring code through storytelling
