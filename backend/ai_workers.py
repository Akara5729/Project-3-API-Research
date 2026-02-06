"""
AI Worker Classes
Interfaces for Gemini (Flash & Pro) and Groq AI APIs with token tracking
"""

from typing import Dict
import os
import time
from dotenv import load_dotenv

# Load environment variables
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
            # Use stable model name for v1beta API
            self.model = genai.GenerativeModel('gemini-pro')
            self.name = "Gemini Flash"
        except ImportError:
            raise ImportError("google-generativeai package not installed. Run: pip install google-generativeai")
    
    def generate_narrative(self, prompt: Dict[str, str]) -> Dict:
        """
        Generate narrative from prompt.
        
        Args:
            prompt: Dict with 'system_message' and 'user_prompt' keys
            
        Returns:
            {
                'provider': str,
                'narrative': str,
                'tokens': {'input': int, 'output': int, 'total': int},
                'response_time_ms': int
            }
        """
        start_time = time.time()
        
        try:
            # Combine system message and user prompt
            full_prompt = f"{prompt['system_message']}\n\n{prompt['user_prompt']}"
            
            # Count input tokens
            token_count = self.model.count_tokens(full_prompt)
            input_tokens = token_count.total_tokens
            
            # Generate content
            response = self.model.generate_content(full_prompt)
            narrative = response.text
            
            # Count output tokens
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
            # Use experimental model for comparison
            self.model = genai.GenerativeModel('gemini-1.5-pro-002')
            self.name = "Gemini Pro"
        except ImportError:
            raise ImportError("google-generativeai package not installed")
    
    def generate_narrative(self, prompt: Dict[str, str]) -> Dict:
        """Generate narrative using Gemini Pro (same interface as Flash)"""
        start_time = time.time()
        
        try:
            full_prompt = f"{prompt['system_message']}\n\n{prompt['user_prompt']}"
            
            # Count input tokens
            token_count = self.model.count_tokens(full_prompt)
            input_tokens = token_count.total_tokens
            
            # Generate content
            response = self.model.generate_content(full_prompt)
            narrative = response.text
            
            # Count output tokens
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


class GroqWorker:
    """Groq Llama 3.1 70B worker"""
    
    def __init__(self):
        api_key = os.getenv('GROQ_API_KEY')
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        try:
            from groq import Groq
            # Simple initialization without extra parameters
            self.client = Groq(api_key=api_key)
            self.model_name = 'llama-3.1-70b-versatile'
            self.name = "Groq Llama 3.1"
        except ImportError:
            raise ImportError("groq package not installed. Run: pip install groq")
        except Exception as e:
            raise Exception(f"Failed to initialize Groq client: {str(e)}")
    
    def generate_narrative(self, prompt: Dict[str, str]) -> Dict:
        """Generate narrative using Groq Llama 3.1"""
        start_time = time.time()
        
        try:
            # Groq uses chat completion format
            completion = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": prompt['system_message']},
                    {"role": "user", "content": prompt['user_prompt']}
                ],
                max_tokens=2048,
                temperature=0.7
            )
            
            narrative = completion.choices[0].message.content
            
            # Groq automatically provides token counts in response!
            input_tokens = completion.usage.prompt_tokens
            output_tokens = completion.usage.completion_tokens
            total_tokens = completion.usage.total_tokens
            
            response_time_ms = int((time.time() - start_time) * 1000)
            
            return {
                'provider': self.name,
                'narrative': narrative,
                'tokens': {
                    'input': input_tokens,
                    'output': output_tokens,
                    'total': total_tokens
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


def test_workers():
    """Test all AI workers with sample prompt"""
    print("\n=== Testing AI Workers ===")
    
    test_prompt = {
        'system_message': 'You are a helpful assistant.',
        'user_prompt': 'Say hello in one sentence.'
    }
    
    workers = [
        ("Gemini Flash", GeminiFlashWorker),
        ("Gemini Pro", GeminiProWorker),
        ("Groq Llama 3.1", GroqWorker)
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
            print(f"  ✗ Failed to initialize: {str(e)}")


if __name__ == '__main__':
    test_workers()
