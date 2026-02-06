# 🚀 AI Token Research System

Full-stack web application untuk membandingkan penggunaan token AI across different models.

## 📋 Quick Start

```powershell
# Start backend + browser
.\scripts\start.bat

# Stop server
.\scripts\stop.bat
```

**Browser auto-opens** ke: http://localhost:8080

---

## 📂 Project Structure

```
Project 3 API Research/
├── backend/              # Backend API (FastAPI)
│   ├── main.py          # Main API server
│   ├── pdf_extractor.py # PDF form field extractor
│   ├── prompt_loader.py # Prompt template loader
│   ├── ai_workers_cloudflare.py  # Cloudflare AI workers
│   └── ...
├── frontend/            # Frontend UI (HTML/Tailwind)
│   └── index.html      # Single page application
├── prompts/            # Prompt templates (markdown)
├── results/            # Generated results (JSON)
├── test_files/         # Sample PDF files for testing
├── scripts/            # Utility scripts
│   ├── start.bat      # Start backend + browser
│   ├── stop.bat       # Stop backend
│   └── run_backend.bat # Backend only
├── docs/               # Documentation
│   ├── QUICK_START.md
│   ├── DEV_LOG.md
│   └── ...
├── .env                # API keys (gitignored)
├── .env.example        # API keys template
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

---

## ⚙️ Setup

### 1. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 2. Configure API Keys
Copy `.env.example` to `.env` and add your keys:
```bash
CLOUDFLARE_ACCOUNT_ID=your_account_id
CLOUDFLARE_API_TOKEN=your_api_token
```

### 3. Run
```powershell
.\scripts\start.bat
```

---

## 🎯 Features

- ✅ PDF form field extraction (AcroForm)
- ✅ **3 Cloudflare AI workers** running in parallel:
  - Llama 3.1 8B
  - Mistral 7B
  - Llama 3.2 3B
- ✅ Automatic token counting
- ✅ Real-time processing (~18 seconds)
- ✅ Beautiful web UI with Tailwind CSS
- ✅ Token comparison table
- ✅ JSON export of results
- ✅ Reactive server status indicator

---

## 📊 Usage

1. **Start system**: `.\scripts\start.bat`
2. **Upload PDF**: Drag & drop fillable PDF form
3. **Wait**: ~18 seconds (parallel processing)
4. **View**: 3 narratives + token comparison
5. **Download**: JSON results for analysis

---

## 🛠️ Development

### Backend Only
```powershell
.\scripts\run_backend.bat
```
Then manually open: http://localhost:8080

### Frontend Development
Edit `frontend/index.html` - changes reflect on refresh

### Add New AI Worker
1. Create worker class in `backend/ai_workers_*.py`
2. Add to `backend/main.py` workers list
3. Restart backend

---

## 📚 Documentation

See `/docs` folder:
- **QUICK_START.md** - Quick commands reference
- **DEV_LOG.md** - Development notes
- **README_DEV_MODE.md** - 2-server development setup

---

## 🔧 Troubleshooting

### Port Already in Use
```powershell
.\scripts\stop.bat
```

### Server Status "Offline"
- Check backend window is running
- Run `.\scripts\start.bat` again

### No Results Display
- Check browser console (F12)
- Verify backend shows "Application startup complete"

---

## 📄 License

For PKL research purposes.

---

## 🎓 Research Focus

Compare AI models across:
- **Token usage** (input/output/total)
- **Response time** (speed)
- **Narrative quality**
- **Cost efficiency**

**Current setup**: 3 Cloudflare AI models (free tier)
