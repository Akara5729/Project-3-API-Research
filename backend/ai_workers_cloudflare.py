"""
Cloudflare Workers AI - Simple & Reliable
Uses REST API with automatic token counting
"""

from typing import Dict
import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()


class CloudflareLlama3Worker:
    """Cloudflare Llama 3.1 8B Instruct"""
    
    def __init__(self):
        self.account_id = os.getenv('CLOUDFLARE_ACCOUNT_ID')
        self.api_token = os.getenv('CLOUDFLARE_API_TOKEN')
        
        if not self.account_id or not self.api_token:
            raise ValueError("CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN required in .env")
        
        self.model = '@cf/meta/llama-3.1-8b-instruct'
        self.name = "Cloudflare Llama 3.1"
        self.api_url = f"https://api.cloudflare.com/client/v4/accounts/{self.account_id}/ai/run/{self.model}"
    
    def generate_narrative(self, prompt: Dict[str, str]) -> Dict:
        start_time = time.time()
        
        try:
            headers = {
                'Authorization': f'Bearer {self.api_token}',
                'Content-Type': 'application/json'
            }
            
            # Cloudflare uses messages format
            payload = {
                'messages': [
                    {'role': 'system', 'content': prompt['system_message']},
                    {'role': 'user', 'content': prompt['user_prompt']}
                ],
                'max_tokens': 2048  # Prevent narrative truncation
            }
            
            response = requests.post(self.api_url, headers=headers, json=payload, timeout=60)
            response.raise_for_status()
            
            data = response.json()
            
            # Cloudflare response format
            if data.get('success'):
                result = data.get('result', {})
                narrative = result.get('response', '')
                
                # Token counts from API response
                usage = result.get('usage', {})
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
                    'word_count': len(narrative.split()) if narrative else 0,
                    'response_time_ms': response_time_ms
                }
            else:
                error_msg = data.get('errors', [{}])[0].get('message', 'Unknown error')
                raise Exception(error_msg)
        
        except Exception as e:
            return {
                'provider': self.name,
                'narrative': '',
                'tokens': {'input': 0, 'output': 0, 'total': 0},
                'response_time_ms': 0,
                'error': str(e)
            }


class CloudflareMistralWorker:
    """Cloudflare Mistral 7B Instruct"""
    
    def __init__(self):
        self.account_id = os.getenv('CLOUDFLARE_ACCOUNT_ID')
        self.api_token = os.getenv('CLOUDFLARE_API_TOKEN')
        
        if not self.account_id or not self.api_token:
            raise ValueError("CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN required in .env")
        
        self.model = '@cf/mistral/mistral-7b-instruct-v0.1'
        self.name = "Cloudflare Mistral 7B"
        self.api_url = f"https://api.cloudflare.com/client/v4/accounts/{self.account_id}/ai/run/{self.model}"
    
    def generate_narrative(self, prompt: Dict[str, str]) -> Dict:
        start_time = time.time()
        
        try:
            headers = {
                'Authorization': f'Bearer {self.api_token}',
                'Content-Type': 'application/json'
            }
            
            payload = {
                'messages': [
                    {'role': 'system', 'content': prompt['system_message']},
                    {'role': 'user', 'content': prompt['user_prompt']}
                ],
                'max_tokens': 2048  # Prevent narrative truncation
            }
            
            response = requests.post(self.api_url, headers=headers, json=payload, timeout=60)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get('success'):
                result = data.get('result', {})
                narrative = result.get('response', '')
                
                usage = result.get('usage', {})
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
                    'word_count': len(narrative.split()) if narrative else 0,
                    'response_time_ms': response_time_ms
                }
            else:
                error_msg = data.get('errors', [{}])[0].get('message', 'Unknown error')
                raise Exception(error_msg)
        
        except Exception as e:
            return {
                'provider': self.name,
                'narrative': '',
                'tokens': {'input': 0, 'output': 0, 'total': 0},
                'response_time_ms': 0,
                'error': str(e)
            }


class CloudflareLlama32Worker:
    """Cloudflare Llama 3.2 3B Instruct"""
    
    def __init__(self):
        self.account_id = os.getenv('CLOUDFLARE_ACCOUNT_ID')
        self.api_token = os.getenv('CLOUDFLARE_API_TOKEN')
        
        if not self.account_id or not self.api_token:
            raise ValueError("CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN required in .env")
        
        self.model = '@cf/meta/llama-3.2-3b-instruct'
        self.name = "Cloudflare Llama 3.2 3B"
        self.api_url = f"https://api.cloudflare.com/client/v4/accounts/{self.account_id}/ai/run/{self.model}"
    
    def generate_narrative(self, prompt: Dict[str, str]) -> Dict:
        start_time = time.time()
        
        try:
            headers = {
                'Authorization': f'Bearer {self.api_token}',
                'Content-Type': 'application/json'
            }
            
            payload = {
                'messages': [
                    {'role': 'system', 'content': prompt['system_message']},
                    {'role': 'user', 'content': prompt['user_prompt']}
                ],
                'max_tokens': 2048  # Prevent narrative truncation
            }
            
            response = requests.post(self.api_url, headers=headers, json=payload, timeout=60)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get('success'):
                result = data.get('result', {})
                narrative = result.get('response', '')
                
                usage = result.get('usage', {})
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
                    'word_count': len(narrative.split()) if narrative else 0,
                    'response_time_ms': response_time_ms
                }
            else:
                error_msg = data.get('errors', [{}])[0].get('message', 'Unknown error')
                raise Exception(error_msg)
        
        except Exception as e:
            return {
                'provider': self.name,
                'narrative': '',
                'tokens': {'input': 0, 'output': 0, 'total': 0},
                'response_time_ms': 0,
                'error': str(e)
            }


if __name__ == '__main__':
    print("\n=== Testing Cloudflare Workers AI ===")
    
    test_prompt = {
        'system_message': 'You are a helpful assistant.',
        'user_prompt': 'Say hello in one sentence.'
    }
    
    workers = [
        ("Llama 3.1", CloudflareLlama3Worker),
        ("Mistral 7B", CloudflareMistralWorker),
        ("Qwen 14B", CloudflareQwenWorker),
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
