# 🔧 Development Mode - 2 Server Setup

## Quick Start

### 1. Start Backend (Terminal 1)

```bash
# Option A: Using batch file
run_backend.bat

# Option B: Manual
.venv\Scripts\activate
python -m uvicorn backend.main:app --host 0.0.0.0 --port 3737 --reload
```

**Backend will run on**: http://localhost:3737

### 2. Start Frontend (VS Code)

1. Open `frontend/index.html` in VS Code
2. Right-click → **"Open with Live Server"**
3. Browser auto-opens at: http://localhost:5757

---

## 🎯 Advantages

✅ **Separated Logs**:
- Terminal 1 = Backend logs only (errors, processing, API calls)
- Browser Console = Frontend logs only (JavaScript errors, fetch issues)

✅ **Hot Reload**:
- Backend: Auto-reload on `.py` file changes
- Frontend: Auto-reload on `.html` file changes

✅ **Easy Debugging**:
- Backend errors visible immediately in terminal
- Copy error messages directly
- No mixed logs

✅ **Independent Restart**:
- Restart backend without affecting frontend
- Refresh frontend without restarting backend

---

## 📊 Server Ports

| Component | URL | Purpose |
|-----------|-----|---------|
| Frontend | http://localhost:5757 | Live Server (HTML/CSS/JS) |
| Backend | http://localhost:3737 | FastAPI (API endpoints) |
| API Docs | http://localhost:3737/docs | Swagger UI |

---

## 🔍 Debugging Tips

### Backend Errors

**Watch Terminal 1** for:
```
ERROR:    Exception in ASGI application
...
ValueError: API key not found
```

**Common Issues**:
- API key missing → Check `.env` file
- PDF not found → Check file path
- Import error → Check dependencies installed

### Frontend Errors

**Open Browser DevTools** (F12):
- Console tab: JavaScript errors
- Network tab: API call failures

**Common Issues**:
- CORS error → Backend CORS already configured ✅
- 404 error → Check API URL is `http://localhost:3737/api/...`
- Fetch failed → Is backend running?

---

## 🚨 Troubleshooting

### Backend won't start on port 3737

**Check if port is in use**:
```bash
netstat -ano | findstr :3737
```

**Kill process** (if needed):
```bash
taskkill /PID <process_id> /F
```

### Live Server not opening

**In VS Code**:
1. Install "Live Server" extension (if not installed)
2. Right-click `index.html`
3. Select "Open with Live Server"

**Or use alternative port**:
- Settings → Live Server → Port → Change to 5500

---

## ✅ Testing Workflow

1. **Start Backend** → See "Uvicorn running on http://0.0.0.0:3737"
2. **Start Frontend** → Browser opens automatically
3. **Upload PDF** → Watch backend terminal for logs:
   ```
   📄 Processing: jj.pdf
     → Extracting PDF fields...
     ✓ Extracted 15 fields
     → Loading prompt template...
     ✓ Prompt loaded
     → Initializing AI workers...
     ✓ Workers ready
     → Generating narratives...
       • Gemini Flash...
         ✓ 1234 tokens, 2000ms
   ```
4. **Check Results** → Frontend displays narratives
5. **Debug if needed** → Copy errors from terminal

---

## 🔄 Switching Back to 1-Server Mode

If you want to go back to single-server mode:

1. Stop both servers
2. Change fetch URLs back to relative (I can help)
3. Run: `python -m uvicorn backend.main:app --reload`
4. Open: http://localhost:8000

---

## 💡 Pro Tips

- Keep both terminals visible side-by-side
- Use VS Code split terminal for easy switching
- Backend terminal shows ALL backend activity
- Browser console shows ALL frontend activity
- Much easier to debug than single server!
