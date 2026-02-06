"""
FastAPI Main Server
Handles PDF uploads, field extraction, and AI narrative generation
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
import os
import shutil
from datetime import datetime
from typing import List, Dict

# Import our backend modules
from backend.pdf_extractor import extract_pdf_fields, get_pdf_info
from backend.prompt_loader import load_article_generation_prompt
# Use Cloudflare Workers AI (simple REST API, auto token counting)
from backend.ai_workers_cloudflare import CloudflareLlama3Worker, CloudflareMistralWorker, CloudflareLlama32Worker
# Use Groq (ultra-fast, REST API)
from backend.ai_workers_groq import GroqLlama3Worker, GroqMixtralWorker

# Initialize FastAPI app
app = FastAPI(
    title="AI Token Research System",
    description="Compare token usage across Gemini Flash, Gemini Pro, and Groq Llama 3.1",
    version="1.0.0"
)

# Enable CORS for frontend-backend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5757",  # Live Server (default)
        "http://localhost:5500",  # Live Server (alternate)
        "http://127.0.0.1:5757",
        "http://127.0.0.1:5500",
        "*"  # Allow all for development
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Temporary upload directory
UPLOAD_DIR = "temp_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/", response_class=HTMLResponse)
async def serve_frontend():
    """Serve the frontend HTML page"""
    frontend_path = os.path.join("frontend", "index.html")
    
    if not os.path.exists(frontend_path):
        return HTMLResponse("""
            <html>
                <head><title>AI Token Research</title></head>
                <body style="font-family: Arial; padding: 40px; text-align: center;">
                    <h1>⚠️ Frontend Not Yet Created</h1>
                    <p>The frontend/index.html file hasn't been created yet.</p>
                    <p>Use the API endpoints directly for now:</p>
                    <ul style="list-style: none;">
                        <li><code>POST /api/upload-pdf</code> - Upload and extract fields</li>
                        <li><code>POST /api/process-and-generate</code> - Generate narratives</li>
                    </ul>
                    <p><a href="/docs">View API Documentation →</a></p>
                </body>
            </html>
        """)
    
    with open(frontend_path, 'r', encoding='utf-8') as f:
        return HTMLResponse(content=f.read())


@app.post("/api/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    """
    Upload PDF and extract form fields.
    
    Returns:
        {
            'filename': str,
            'pdf_info': {...},
            'fields': [{name: str, value: str}]
        }
    """
    # Validate file type
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="File must be a PDF")
    
    # Save uploaded file temporarily
    temp_path = os.path.join(UPLOAD_DIR, file.filename)
    
    try:
        with open(temp_path, 'wb') as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Get PDF info
        pdf_info = get_pdf_info(temp_path)
        
        # Extract fields
        fields = extract_pdf_fields(temp_path)
        
        return JSONResponse({
            'status': 'success',
            'filename': file.filename,
            'pdf_info': pdf_info,
            'fields': fields,
            'field_count': len(fields)
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing PDF: {str(e)}")
    
    finally:
        # Clean up temp file
        if os.path.exists(temp_path):
            os.remove(temp_path)


@app.post("/api/process-and-generate")
async def process_and_generate(file: UploadFile = File(...)):
    """
    Full workflow: Upload PDF → Extract fields → Generate narratives with 3 AI workers (PARALLEL).
    
    Returns:
        {
            'timestamp': str,
            'pdf_filename': str,
            'extracted_fields': [...],
            'results': [
                {provider: str, narrative: str, tokens: {...}, response_time_ms: int},
                ...
            ],
            'token_comparison': {...}
        }
    """
    # Validate file
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="File must be a PDF")
    
    temp_path = os.path.join(UPLOAD_DIR, file.filename)
    
    try:
        # Save file
        with open(temp_path, 'wb') as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        print(f"\n{'='*60}")
        print(f"📄 Processing: {file.filename}")
        print(f"{'='*60}")
        
        # Step 1: Extract fields
        print("  [1/4] 📋 Extracting PDF fields...")
        fields = extract_pdf_fields(temp_path)
        
        if not fields:
            raise HTTPException(status_code=400, detail="No form fields found in PDF")
        
        print(f"  ✓ Extracted {len(fields)} fields")
        
        # Step 2: Load prompt template
        print("  [2/4] 📝 Loading prompt template...")
        prompt = load_article_generation_prompt(fields)
        print("  ✓ Prompt loaded")
        
        # Step 3: Initialize AI workers
        print("  [3/4] 🤖 Initializing AI workers...")
        workers = [
            # Cloudflare Workers (3) - WORKING PERFECTLY!
            CloudflareLlama3Worker(),
            CloudflareMistralWorker(),
            CloudflareLlama32Worker(),
            # Groq Workers (2) - Disabled due to API compatibility issues
            # GroqLlama3Worker(),
            # GroqMixtralWorker()
        ]
        print(f"  ✓ {len(workers)} workers ready")
        
        # Step 4: Generate narratives (PARALLEL!)
        print(f"  [4/4] ⚡ Generating narratives (PARALLEL)...")
        print(f"  {'─'*56}")
        
        import asyncio
        
        async def generate_with_progress(worker, worker_num):
            """Generate narrative with progress indicator"""
            print(f"  [{worker_num}/3] 🚀 Starting: {worker.name}...")
            result = await asyncio.to_thread(worker.generate_narrative, prompt)
            
            if 'error' in result:
                print(f"  [{worker_num}/3] ✗ {worker.name}: {result['error'][:80]}...")
            else:
                print(f"  [{worker_num}/3] ✓ {worker.name}: {result['tokens']['total']} tokens, {result['response_time_ms']}ms")
            
            return result
        
        # Run all workers concurrently!
        tasks = [generate_with_progress(worker, i+1) for i, worker in enumerate(workers)]
        results = await asyncio.gather(*tasks)
        
        print(f"  {'─'*56}")
        print("  ✅ All narratives generated!")
        
        # Step 5: Prepare response
        timestamp = datetime.now().isoformat()
        
        # Calculate comparison metrics (only for successful results)
        valid_results = [r for r in results if not r.get('error') and r['tokens']['total'] > 0]
        
        if valid_results:
            token_comparison = {
                'fastest_provider': min(valid_results, key=lambda x: x['response_time_ms'])['provider'],
                'most_efficient': min(valid_results, key=lambda x: x['tokens']['total'])['provider'],
                'average_tokens': sum(r['tokens']['total'] for r in valid_results) // len(valid_results)
            }
        else:
            token_comparison = {
                'fastest_provider': 'N/A',
                'most_efficient': 'N/A',
                'average_tokens': 0
            }
        
        # Save results to file
        result_filename = f"result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        result_path = os.path.join("results", result_filename)
        
        os.makedirs("results", exist_ok=True)
        
        import json
        with open(result_path, 'w', encoding='utf-8') as f:
            json.dump({
                'timestamp': timestamp,
                'pdf_filename': file.filename,
                'extracted_fields': fields,
                'results': results,
                'token_comparison': token_comparison
            }, f, indent=2, ensure_ascii=False)
        
        # Save each narrative as separate text file
        print(f"\n  💾 Saving individual narratives...")
        for i, result in enumerate(valid_results, 1):
            # Clean provider name for filename
            provider_name = result['provider'].replace(' ', '_').replace('.', '')
            narrative_filename = f"narrative_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{provider_name}.txt"
            narrative_path = os.path.join("results", narrative_filename)
            
            with open(narrative_path, 'w', encoding='utf-8') as f:
                f.write(f"Provider: {result['provider']}\n")
                f.write(f"Timestamp: {timestamp}\n")
                f.write(f"Tokens: {result['tokens']['total']} (Input: {result['tokens']['input']}, Output: {result['tokens']['output']})\n")
                f.write(f"Response Time: {result['response_time_ms']}ms\n")
                f.write(f"\n{'='*60}\n\n")
                f.write(result['narrative'])
            
            print(f"    ✓ {narrative_filename}")
        
        print(f"\n  💾 Results saved to: {result_path}")
        print(f"{'='*60}\n")
        
        return JSONResponse({
            'status': 'success',
            'timestamp': timestamp,
            'pdf_filename': file.filename,
            'extracted_fields': fields,
            'results': results,
            'token_comparison': token_comparison,
            'saved_to': result_filename
        })
    
    except HTTPException:
        raise
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing PDF: {str(e)}")
    
    finally:
        # Clean up
        if os.path.exists(temp_path):
            os.remove(temp_path)


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "ok", "message": "Server is running"}


if __name__ == "__main__":
    import uvicorn
    print("\n🚀 Starting AI Token Research Server...")
    print("📖 API Docs: http://localhost:8000/docs")
    print("🌐 Frontend: http://localhost:8000/\n")
    
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
