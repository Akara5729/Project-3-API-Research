# Quick instructions to disable Groq temporarily

1. Open: backend/main.py
2. Find line ~150: workers = [...]
3. Comment out GroqWorker():

```python
workers = [
    GeminiFlashWorker(),
    GeminiProWorker(),
    # GroqWorker()  # Disabled due to SDK issue
]
```

4. Save file
5. Backend will auto-reload
6. Upload PDF again - should work with 2 workers!

## Your research can continue with just Gemini Flash vs Pro comparison!
