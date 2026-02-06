# 🚀 Quick Commands

## Start System
```powershell
.\start.bat
```
- Auto-opens backend in **separate window**
- Auto-opens browser
- Can close starter window after

## Stop System
```powershell
.\stop.bat
```
- Kills all backend processes
- Closes port 8080
- Clean shutdown

---

## Alternative: Manual Control

### Start Backend Only
```powershell
.\run_backend.bat
```

### Stop Backend
- Close the backend window, OR
- Run `.\stop.bat`

---

## Backend Window

After running `.\start.bat`, you'll see **2 windows**:

1. **Starter window** (can close this)
2. **Backend window** (keep open while using app)
   - Shows all processing logs
   - CTRL+C in THIS window will stop server

---

## Troubleshooting

### "Port already in use"
```powershell
.\stop.bat
```
Then start again.

### Backend won't stop
Run stop.bat twice, or:
```powershell
netstat -ano | findstr :8080
taskkill /F /PID <number>
```

---

## Usage Flow

```
1. .\start.bat       → Backend + Browser open
2. Close starter     → (optional, backend keeps running)  
3. Use app           → Upload PDFs, generate narratives
4. .\stop.bat        → Clean shutdown when done
```

Simple! 🎯
