"""
Alternative: AI Workers WITHOUT Groq (temporary)
Use this if Groq keeps having issues - we can test with just Gemini Flash & Pro
"""

from typing import Dict
import os
import time
from dotenv import load_dotenv

load_dotenv()


class GeminiFlashWorker:
    """Google Gemini 1.5 Flash worker"""
    
    def __init__(self):
        api_key = os.getenv('GOOGLE_API_KEY')
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in environment variables")
        
        try:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel('gemini-1.5-flash')
            self.name = "Gemini Flash"
        except ImportError:
            raise ImportError("google-generativeai package not installed")
    
    def generate_narrative(self, prompt: Dict[str, str]) -> Dict:
        start_time = time.time()
        
        try:
            full_prompt = f"{prompt['system_message']}\n\n{prompt['user_prompt']}"
            token_count = self.model.count_tokens(full_prompt)
            input_tokens = token_count.total_tokens
            
            response = self.model.generate_content(full_prompt)
            narrative = response.text
            
            output_token_count = self.model.count_tokens(narrative)
            output_tokens = output_token_count.total_tokens
            
            response_time_ms = int((time.time() - start_time) * 1000)
            
            return {
                'provider': self.name,
                'narrative': narrative,
                'tokens': {
                    'input': input_tokens,
                    'output': output_tokens,
                    'total': input_tokens + output_tokens
                },
                'response_time_ms': response_time_ms
            }
        
        except Exception as e:
            return {
                'provider': self.name,
                'narrative': '',
                'tokens': {'input': 0, 'output': 0, 'total': 0},
                'response_time_ms': 0,
                'error': str(e)
            }


class GeminiProWorker:
    """Google Gemini 1.5 Pro worker"""
    
    def __init__(self):
        api_key = os.getenv('GOOGLE_API_KEY')
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in environment variables")
        
        try:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel('gemini-1.5-pro')
            self.name = "Gemini Pro"
        except ImportError:
            raise ImportError("google-generativeai package not installed")
    
    def generate_narrative(self, prompt: Dict[str, str]) -> Dict:
        start_time = time.time()
        
        try:
            full_prompt = f"{prompt['system_message']}\n\n{prompt['user_prompt']}"
            token_count = self.model.count_tokens(full_prompt)
            input_tokens = token_count.total_tokens
            
            response = self.model.generate_content(full_prompt)
            narrative = response.text
            
            output_token_count = self.model.count_tokens(narrative)
            output_tokens = output_token_count.total_tokens
            
            response_time_ms = int((time.time() - start_time) * 1000)
            
            return {
                'provider': self.name,
                'narrative': narrative,
                'tokens': {
                    'input': input_tokens,
                    'output': output_tokens,
                    'total': input_tokens + output_tokens
                },
                'response_time_ms': response_time_ms
            }
        
        except Exception as e:
            return {
                'provider': self.name,
                'narrative': '',
                'tokens': {'input': 0, 'output': 0, 'total': 0},
                'response_time_ms': 0,
                'error': str(e)
            }


# Dummy Groq worker that returns error message
class GroqWorker:
    """Groq Worker - Currently Disabled due to compatibility issues"""
    
    def __init__(self):
        self.name = "Groq Llama 3.1 (Disabled)"
    
    def generate_narrative(self, prompt: Dict[str, str]) -> Dict:
        return {
            'provider': self.name,
            'narrative': 'Groq worker temporarily disabled due to SDK compatibility issues. Research can proceed with Gemini Flash and Pro.',
            'tokens': {'input': 0, 'output': 0, 'total': 0},
            'response_time_ms': 0,
            'error': 'Worker disabled - SDK compatibility issue'
        }


if __name__ == '__main__':
    print("\n=== Testing AI Workers (No Groq) ===")
    
    test_prompt = {
        'system_message': 'You are a helpful assistant.',
        'user_prompt': 'Say hello in one sentence.'
    }
    
    workers = [
        ("Gemini Flash", GeminiFlashWorker),
        ("Gemini Pro", GeminiProWorker),
    ]
    
    for name, WorkerClass in workers:
        try:
            print(f"\n→ Testing {name}...")
            worker = WorkerClass()
            result = worker.generate_narrative(test_prompt)
            
            if 'error' in result:
                print(f"  ✗ Error: {result['error']}")
            else:
                print(f"  ✓ Response: {result['narrative'][:100]}...")
                print(f"  ✓ Tokens: {result['tokens']}")
                print(f"  ✓ Time: {result['response_time_ms']}ms")
        
        except Exception as e:
            print(f"  ✗ Failed: {str(e)}")
