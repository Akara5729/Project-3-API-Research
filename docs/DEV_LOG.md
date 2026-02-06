# 📋 Development Log - Project 3: AI API Token Research

> **Project Goal**: Riset dan perbandingan token usage dari berbagai AI API (Gemini Flash, Gemini Pro, Groq Llama 3.1) untuk narrative generation dari PDF form interaktif.

---

## 🎯 Plan Phase

### [2026-02-04 10:33] Initial Planning & Brainstorming

- [x] Review existing prompt templates di folder `prompts/`
- [x] Identifikasi AI Workers yang gratis (Gemini Flash, Gemini Pro, Groq)
- [ ] Setup API keys untuk 3 AI providers
- [ ] Design system architecture
- [ ] Create implementation plan
- [ ] Choose tech stack (Python/Node.js)

#### Pemikiran:
User sudah memiliki prompt templates yang bagus untuk:
1. **Article generation** - membuat naratif dari PDF fields
2. **Sample data generation** - generate data fiktif untuk form

Prompt sudah dirancang untuk work dengan berbagai AI providers (OpenAI, Anthropic, Cloudflare, Gemini).

**PDF Extraction Documentation Review**:
- User sudah punya 2 file dokumentasi: `how-to-extract-pdf-fields.md` dan `pdf-extraction-quick-reference.md`
- Dokumentasi dalam TypeScript menggunakan `pdfjs-dist` library
- Extraction methods:
  1. **AcroForm extraction** - untuk fillable PDF forms (primary method)
  2. **Text extraction** - fallback untuk static PDFs  
  3. **OCR extraction** - untuk scanned PDFs (using Tesseract)
- Field types: Text (`Tx`), Checkbox (`Btn`), Dropdown (`Ch`)

**Challenge**: Perlu convert TypeScript logic ke Python yang lebih sederhana
- TypeScript: pdfjs-dist (Mozilla PDF.js)
- Python equivalent: PyPDF2, pdfplumber, atau pypdf

**Next Step**: Buat Python implementation yang sederhana menggunakan library PyPDF2/pdfplumber.

---

## 🔨 Build Phase

### [2026-02-04 11:25] Backend Development Complete

**Files Created**:
- `backend/pdf_extractor.py` - Extracts AcroForm fields using PyPDF2
- `backend/prompt_loader.py` - Loads markdown templates, replaces variables
- `backend/ai_workers.py` - Gemini Flash, Gemini Pro, Groq workers with token counting
- `backend/main.py` - FastAPI server with upload & processing endpoints

**Key Features**:
- PDF field extraction with name cleaning
- Automatic token counting for all 3 AI providers
- Sequential processing (easier to debug, clear logs)
- Results auto-saved to `results/` folder as JSON

#### API Endpoints:
```
GET  /               - Serve frontend
POST /api/upload-pdf - Upload & extract fields
POST /api/process-and-generate - Full workflow
GET  /api/health     - Health check
```

### [2026-02-04 11:28] Frontend Development Complete

**File Created**:
- `frontend/index.html` - Single-page app with Tailwind CSS

**UI Components**:
1. **Upload Section**: Drag-and-drop PDF zone, file validation
2. **Loading State**: Animated spinner with provider progress indicators
3. **Results Display**:
   - Token comparison table with badges (Fastest, Most Efficient)
   - 3 narrative cards with color-coded borders
   - Download JSON button
4. **Design**: Gradient background, glassmorphism effects, fully responsive

**Tech Stack**:
- HTML + Tailwind CSS (CDN)
- Vanilla JavaScript (Fetch API)
- No frameworks - simple for PKL project

---

## 🔨 Build Phase (Continued)

### [Status: Not Started]

- [ ] Setup project structure
- [ ] Install dependencies
- [ ] Configure environment variables
- [ ] Implement PDF parser
- [ ] Create AI worker integrations
- [ ] Build token counter
- [ ] Develop output/reporting system

---

## 🐛 Debug Phase

### [Status: Not Started]

- [ ] Test PDF extraction
- [ ] Verify API connections
- [ ] Validate token counting accuracy
- [ ] Compare outputs across AI providers

---

## 📊 Research Findings

_To be filled as research progresses_

### Token Usage Comparison

| AI Provider | Model | Avg Input Tokens | Avg Output Tokens | Total | Cost |
|------------|-------|------------------|-------------------|-------|------|
| Google Gemini Flash | gemini-1.5-flash | - | - | - | Free |
| Google Gemini Pro | gemini-1.5-pro | - | - | - | Free |
| Groq | llama-3.1-70b | - | - | - | Free |

---

## 🔍 Notes & Observations

_Development notes and insights during implementation_

