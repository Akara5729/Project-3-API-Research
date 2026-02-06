# 🔑 Groq API Setup - Complete Guide

## Step-by-Step: Create Groq API Key

### 1. Sign Up / Login to Groq
Visit: **https://console.groq.com/**

**First time?**
- Click "Sign Up" (gratis!)
- Gunakan Google/GitHub account atau email
- Verify email jika perlu

### 2. Navigate to API Keys
Setelah login:
1. Klik menu **"API Keys"** di sidebar kiri
2. Atau langsung: https://console.groq.com/keys

### 3. Create New API Key
1. Click **"Create API Key"** button
2. Optional: Kasih nama (e.g., "Token Research App")
3. Click **"Submit"**
4. **IMPORTANT**: Copy key IMMEDIATELY! (only shown once)
   - Format: `gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`

### 4. Verify Key Format
✅ **Valid key format**:
```
gsk_YOUR_DEMO_KEY_EXAMPLE_XXXXXXXXXXXXXXXXXXXXXXXX
```

❌ **Invalid** (too short, wrong prefix):
```
gsk_12345
api_key_test
```

**Key length**: ~52-56 characters
**Prefix**: Must start with `gsk_`

---

## 🔧 Update .env File

Open: `c:\Kuliah\PKL\Project 3 API Research\.env`

**Replace line 3**:
```bash
GROQ_API_KEY=gsk_YOUR_NEW_KEY_HERE
```

**Example** (dengan key yang valid):
```bash
GROQ_API_KEY=gsk_YOUR_DEMO_KEY_EXAMPLE_XXXXXXXXXXXXXXXXXXXXXXXX
```

⚠️ **No spaces**, **no quotes**, **exact copy-paste**!

---

## 🧪 Test Groq API Key

**Quick test script**:

```bash
python backend/ai_workers_groq.py
```

**Expected output** (if key valid):
```
=== Testing Groq Workers ===

→ Testing Groq Llama 3.1 70b...
  ✓ Response: Hello! Nice to meet you...
  ✓ Tokens: {'input': 15, 'output': 10, 'total': 25}
  ✓ Time: 800ms
```

**If error**:
```
✗ Error: 401 Client Error: Unauthorized
```
= Key masih invalid/expired

---

## 🔍 Troubleshooting

### Issue 1: Still 401 Unauthorized

**Possible causes**:
1. ❌ Key copied incorrectly (typo, extra space)
2. ❌ Key expired (regenerate new one)
3. ❌ Account not verified
4. ❌ Free tier limit reached

**Solution**:
1. Delete old key di Groq console
2. Create **brand new** key
3. Copy **exactly** (triple-click to select all)
4. Paste to `.env` line 3
5. Save file
6. Restart backend: `.\start.bat`

### Issue 2: Rate Limit

Groq free tier: **14,400 requests/day**

If exceeded:
```
429 Too Many Requests
```

**Solution**: Wait 24 hours or upgrade account

### Issue 3: Network Error

```
Connection timeout
SSL Error
```

**Solution**: 
- Check internet connection
- Try VPN if blocked
- Check firewall

---

## ✅ Verification Checklist

- [ ] Groq account created & verified
- [ ] API key generated (starts with `gsk_`)
- [ ] Key copied correctly (52-56 chars)
- [ ] `.env` file updated (line 3)
- [ ] No extra spaces/quotes in `.env`
- [ ] File saved
- [ ] Backend restarted
- [ ] Test script passed

---

## 🎯 Alternative: Just Use Cloudflare (Already Working!)

**Current working setup**:
- ✅ Cloudflare Llama 3.1: 3 seconds
- ✅ Cloudflare Llama 3.2 3B: 1.4 seconds  
- ✅ Cloudflare Mistral 7B: 18 seconds

**3 workers sudah cukup untuk PKL research!**

Groq bisa ditambahkan nanti setelah key issue resolved.

---

## 📞 Need Help?

1. Screenshot full error dari terminal
2. Show first 10 chars dari API key: `gsk_rU7Iam...`
3. Screenshot Groq console (API Keys page)

I can debug lebih detail!
