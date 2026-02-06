"""
AI Workers - Simplified Version (No Token Counting Issues)
This version generates narratives successfully without relying on countTokens()
"""

from typing import Dict
import os
import time
from dotenv import load_dotenv

load_dotenv()


class GeminiFlashWorker:
    """Google Gemini Pro worker (simplified)"""
    
    def __init__(self):
        api_key = os.getenv('GOOGLE_API_KEY')
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in environment variables")
        
        try:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            # Use correct model format with models/ prefix
            self.model = genai.GenerativeModel('models/gemini-pro')
            self.name = "Gemini Pro"
        except ImportError:
            raise ImportError("google-generativeai package not installed")
    
    def generate_narrative(self, prompt: Dict[str, str]) -> Dict:
        start_time = time.time()
        
        try:
            full_prompt = f"{prompt['system_message']}\n\n{prompt['user_prompt']}"
            
            # Generate content
            response = self.model.generate_content(full_prompt)
            narrative = response.text
            
            # Estimate tokens (rough approximation: 1 token ≈ 4 characters)
            input_tokens = len(full_prompt) // 4
            output_tokens = len(narrative) // 4
            
            response_time_ms = int((time.time() - start_time) * 1000)
            
            return {
                'provider': self.name,
                'narrative': narrative,
                'tokens': {
                    'input': input_tokens,
                    'output': output_tokens,
                    'total': input_tokens + output_tokens
                },
                'response_time_ms': response_time_ms,
                'note': 'Token count is estimated (1 token ≈ 4 chars)'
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
    """Second Gemini worker for comparison"""
    
    def __init__(self):
        api_key = os.getenv('GOOGLE_API_KEY')
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in environment variables")
        
        try:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            # Use same model with different temperature for variation
            self.model = genai.GenerativeModel(
                'models/gemini-pro',
                generation_config={"temperature": 0.9}
            )
            self.name = "Gemini Pro (High Temp)"
        except ImportError:
            raise ImportError("google-generativeai package not installed")
    
    def generate_narrative(self, prompt: Dict[str, str]) -> Dict:
        start_time = time.time()
        
        try:
            full_prompt = f"{prompt['system_message']}\n\n{prompt['user_prompt']}"
            
            response = self.model.generate_content(full_prompt)
            narrative = response.text
            
            # Estimate tokens
            input_tokens = len(full_prompt) // 4
            output_tokens = len(narrative) // 4
            
            response_time_ms = int((time.time() - start_time) * 1000)
            
            return {
                'provider': self.name,
                'narrative': narrative,
                'tokens': {
                    'input': input_tokens,
                    'output': output_tokens,
                    'total': input_tokens + output_tokens
                },
                'response_time_ms': response_time_ms,
                'note': 'Token count is estimated (1 token ≈ 4 chars)'
            }
        
        except Exception as e:
            return {
                'provider': self.name,
                'narrative': '',
                'tokens': {'input': 0, 'output': 0, 'total': 0},
                'response_time_ms': 0,
                'error': str(e)
            }
