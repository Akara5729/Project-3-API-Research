"""
Prompt Template Loader
Loads and processes markdown prompt templates with variable replacement
"""

from typing import Dict, List
import re
import os
from datetime import datetime


def load_article_generation_prompt(fields: List[Dict[str, str]]) -> Dict[str, str]:
    """
    Load article generation prompt template and replace variables.
    
    Args:
        fields: List of extracted PDF fields [{name: str, value: str}]
        
    Returns:
        Dictionary with 'system_message' and 'user_prompt' keys
    """
    # Path to prompt template
    prompt_path = os.path.join(
        os.path.dirname(__file__),
        '..',
        'prompts',
        'article-generation-prompt.md'
    )
    
    # Read template file
    with open(prompt_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract system message and user prompt
    template = _parse_markdown_template(content)
    
    # Prepare variables
    fields_list = '\n'.join([f"{field['name']}: {field['value']}" for field in fields])
    date_context = _get_date_context()
    
    variables = {
        'TODAY_DATE': date_context['date'],
        'DAY_OF_WEEK': date_context['day'],
        'FIELDS_LIST': fields_list
    }
    
    # Replace variables in user prompt
    user_prompt = _replace_variables(template['user_prompt'], variables)
    
    return {
        'system_message': template['system_message'],
        'user_prompt': user_prompt
    }


def _parse_markdown_template(content: str) -> Dict[str, str]:
    """
    Extract system message and user prompt from markdown template.
    
    Expected format:
        ## System Message
        <system message content>
        
        ## User Prompt Template
        ```
        <user prompt content>
        ```
    """
    # Extract System Message
    system_match = re.search(
        r'## System Message\s+(.*?)(?=\n##|\n---|\Z)',
        content,
        re.DOTALL
    )
    system_message = system_match.group(1).strip() if system_match else ''
    
    # Extract User Prompt Template (inside code block)
    user_match = re.search(
        r'## User Prompt Template\s+```\s+(.*?)```',
        content,
        re.DOTALL
    )
    user_prompt = user_match.group(1).strip() if user_match else ''
    
    return {
        'system_message': system_message,
        'user_prompt': user_prompt
    }


def _replace_variables(template: str, variables: Dict[str, str]) -> str:
    """
    Replace {{VARIABLE_NAME}} placeholders with actual values.
    
    Example:
        "Today is {{TODAY_DATE}}" -> "Today is February 4, 2026"
    """
    result = template
    
    for key, value in variables.items():
        placeholder = f"{{{{{key}}}}}"  # {{KEY}}
        result = result.replace(placeholder, value)
    
    return result


def _get_date_context() -> Dict[str, str]:
    """
    Get current date information for prompts.
    
    Returns:
        {'date': 'February 4, 2026', 'day': 'Tuesday'}
    """
    now = datetime.now()
    
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    months = [
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ]
    
    day_of_week = days[now.weekday()]
    formatted_date = f"{months[now.month - 1]} {now.day}, {now.year}"
    
    return {
        'date': formatted_date,
        'day': day_of_week
    }


def load_sample_data_prompt(field_names: List[str], document_context: str = 'Form fields') -> Dict[str, str]:
    """
    Load sample data generation prompt (optional - for generating test data).
    
    Args:
        field_names: List of field names
        document_context: Description of document type
        
    Returns:
        Dictionary with 'system_message' and 'user_prompt' keys
    """
    prompt_path = os.path.join(
        os.path.dirname(__file__),
        '..',
        'prompts',
        'sample-data-generation-prompt.md'
    )
    
    with open(prompt_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    template = _parse_markdown_template(content)
    
    # Prepare variables
    fields_list = ', '.join(field_names)
    date_context = _get_date_context()
    
    variables = {
        'TODAY_DATE': date_context['date'],
        'DAY_OF_WEEK': date_context['day'],
        'DOCUMENT_CONTEXT': document_context,
        'FIELDS_LIST': fields_list
    }
    
    user_prompt = _replace_variables(template['user_prompt'], variables)
    
    return {
        'system_message': template['system_message'],
        'user_prompt': user_prompt
    }


if __name__ == '__main__':
    # Test prompt loader
    test_fields = [
        {'name': 'Buyer Name', 'value': 'John Smith'},
        {'name': 'Contract Date', 'value': 'February 4, 2026'},
        {'name': 'Email Address', 'value': 'john@example.com'}
    ]
    
    print("\n=== Testing Prompt Loader ===")
    prompt = load_article_generation_prompt(test_fields)
    
    print(f"\nSystem Message ({len(prompt['system_message'])} chars):")
    print(prompt['system_message'][:200] + "...")
    
    print(f"\nUser Prompt ({len(prompt['user_prompt'])} chars):")
    print(prompt['user_prompt'][:300] + "...")
