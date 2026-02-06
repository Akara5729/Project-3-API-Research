# Groq API Key Issue - How to Fix

## Problem
```
401 Client Error: Unauthorized for url: https://api.groq.com/openai/v1/chat/completions
```

## Current Key (in .env)
```
GROQ_API_KEY=gsk_YOUR_OLD_KEY_HERE_REPLACED
```

**Issue**: Key mungkin expired atau invalid.

---

## 🔧 Solution: Generate New Groq API Key

### Step 1: Visit Groq Console
https://console.groq.com/keys

### Step 2: Create New API Key
1. Login/Sign up (gratis!)
2. Click "Create API Key"
3. Copy key (starts with `gsk_...`)

### Step 3: Update .env
Replace line 3 di `.env` dengan key baru:
```
GROQ_API_KEY=gsk_YOUR_NEW_KEY_HERE
```

### Step 4: Restart Backend
```powershell
.\start.bat
```

---

## 🎯 Alternative: Disable Groq (Keep 3 Cloudflare Only)

Jika tidak mau ribet dengan Groq key, kita bisa:

**Option A**: Comment out Groq workers di `backend/main.py`
**Option B**: Keep 3 Cloudflare saja (sudah jalan sempurna!)

3 workers sudah cukup untuk research comparison!

---

## ✅ What's Working Now
- Cloudflare Llama 3.1: ✓ 1429 tokens, 2817ms
- Cloudflare Llama 3.2 3B: ✓ 1429 tokens, 2831ms  
- Cloudflare Mistral 7B: ✓ 1641 tokens, 17600ms

**System sudah functional dengan 3 workers!**
