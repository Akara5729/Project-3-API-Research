"""
Groq AI Workers - Using REST API (No SDK issues!)
Ultra-fast inference with generous free tier
"""

from typing import Dict
import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()


class GroqLlama3Worker:
    """Groq Llama 3.1 70B - Fastest LLM inference"""
    
    def __init__(self):
        self.api_key = os.getenv('GROQ_API_KEY')
        
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        self.model = 'llama-3.1-70b-versatile'  # Correct Groq model name
        self.name = "Groq Llama 3.1 70B"
        self.api_url = "https://api.groq.com/openai/v1/chat/completions"
    
    def generate_narrative(self, prompt: Dict[str, str]) -> Dict:
        start_time = time.time()
        
        try:
            headers = {
                'Authorization': f'Bearer {self.api_key}',
                'Content-Type': 'application/json'
            }
            
            # OpenAI-compatible format
            payload = {
                'model': self.model,
                'messages': [
                    {'role': 'system', 'content': prompt['system_message']},
                    {'role': 'user', 'content': prompt['user_prompt']}
                ],
                'max_tokens': 256,
                'temperature': 0.7
            }
            
            response = requests.post(self.api_url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            
            # Extract response
            narrative = data['choices'][0]['message']['content']
            
            # Token counts from API response
            usage = data.get('usage', {})
            input_tokens = usage.get('prompt_tokens', 0)
            output_tokens = usage.get('completion_tokens', 0)
            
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


class GroqMixtralWorker:
    """Groq Mixtral 8x7B - Mixture of Experts"""
    
    def __init__(self):
        self.api_key = os.getenv('GROQ_API_KEY')
        
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        self.model = 'mixtral-8x7b-32768'
        self.name = "Groq Mixtral 8x7B"
        self.api_url = "https://api.groq.com/openai/v1/chat/completions"
    
    def generate_narrative(self, prompt: Dict[str, str]) -> Dict:
        start_time = time.time()
        
        try:
            headers = {
                'Authorization': f'Bearer {self.api_key}',
                'Content-Type': 'application/json'
            }
            
            payload = {
                'model': self.model,
                'messages': [
                    {'role': 'system', 'content': prompt['system_message']},
                    {'role': 'user', 'content': prompt['user_prompt']}
                ],
                'max_tokens': 256,
                'temperature': 0.7
            }
            
            response = requests.post(self.api_url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            
            narrative = data['choices'][0]['message']['content']
            
            usage = data.get('usage', {})
            input_tokens = usage.get('prompt_tokens', 0)
            output_tokens = usage.get('completion_tokens', 0)
            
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


if __name__ == '__main__':
    print("\n=== Testing Groq Workers ===")
    
    test_prompt = {
        'system_message': 'You are a helpful assistant.',
        'user_prompt': 'Say hello in one sentence.'
    }
    
    workers = [
        ("Groq Llama 3.1 70B", GroqLlama3Worker),
        ("Groq Mixtral 8x7B", GroqMixtralWorker),
    ]
    
    for name, WorkerClass in workers:
        try:
            print(f"\n→ Testing {name}...")
            worker = WorkerClass()
            result = worker.generate_narrative(test_prompt)
            
            if 'error' in result:
                print(f"  ✗ Error: {result['error']}")
            else:
                print(f"  ✓ Response: {result['narrative'][:80]}...")
                print(f"  ✓ Tokens: {result['tokens']}")
                print(f"  ✓ Time: {result['response_time_ms']}ms")
        
        except Exception as e:
            print(f"  ✗ Failed: {str(e)}")
