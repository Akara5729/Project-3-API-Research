# 📁 Project Structure

```
Project 3 API Research/
├── 📂 backend/              # Backend API (FastAPI)
│   ├── main.py             # Main API server
│   ├── pdf_extractor.py    # PDF form field extractor
│   ├── prompt_loader.py    # Prompt template loader  
│   ├── ai_workers_cloudflare.py  # Cloudflare AI workers (ACTIVE)
│   ├── ai_workers_groq.py  # Groq AI workers (disabled)
│   ├── ai_workers.py       # Old Gemini workers (unused)
│   └── check_models.py     # Utility: check available models
│
├── 📂 frontend/             # Frontend UI
│   └── index.html          # Single page application (Tailwind CSS)
│
├── 📂 prompts/              # Prompt templates (markdown)
│   ├── article-generation-prompt.md
│   └── README.md
│
├── 📂 results/              # Generated results (JSON)
│   └── result_*.json       # Timestamped result files
│
├── 📂 test_files/           # Sample files for testing
│   └── JJ.pdf              # Buyer Agency Contract sample
│
├── 📂 scripts/              # Utility scripts
│   ├── start.bat           # Start backend + browser
│   ├── stop.bat            # Stop backend
│   └── run_backend.bat     # Backend only
│
├── 📂 docs/                 # Documentation
│   ├── QUICK_START.md      # Quick commands reference
│   ├── DEV_LOG.md          # Development notes
│   ├── README_DEV_MODE.md  # 2-server development setup
│   ├── GROQ_SETUP_GUIDE.md # Groq API setup (troubleshooting)
│   ├── GROQ_FIX.md         # Groq fixes attempted
│   ├── DISABLE_GROQ.md     # How to disable Groq
│   └── FRONTEND_DEBUG.md   # Frontend debugging guide
│
├── 📂 temp_uploads/         # Temporary PDF uploads (auto-cleaned)
│
├── 📂 .venv/                # Python virtual environment
│
├── .env                     # API keys (DO NOT COMMIT!)
├── .env.example             # API keys template
├── .gitignore               # Git ignore rules
├── requirements.txt         # Python dependencies
├── README.md                # Main documentation
├── start.bat                # Quick start (wrapper)
└── stop.bat                 # Quick stop (wrapper)
```

---

## 🎯 Key Directories

### `/backend`
Core API logic, PDF processing, AI integrations

### `/frontend`  
Single HTML file with Tailwind CSS styling

### `/prompts`
Markdown templates for AI narrative generation

### `/results`
JSON output files from each processing run

### `/scripts`
Actual batch files for starting/stopping server

### `/docs`
All documentation, guides, troubleshooting

---

## 🚀 Quick Navigation

**Start here**: `README.md`  
**Quick commands**: `docs/QUICK_START.md`  
**Troubleshooting**: `docs/` folder  
**Test PDF**: `test_files/JJ.pdf`  
**Latest results**: `results/` folder
