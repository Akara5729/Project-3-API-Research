"""
PDF Field Extractor
Extracts form fields from interactive PDF files using PyPDF2
"""

from typing import List, Dict
import PyPDF2
import os


def extract_pdf_fields(pdf_path: str) -> List[Dict[str, str]]:
    """
    Extract fillable form fields from a PDF file.
    
    Args:
        pdf_path: Path to the PDF file
        
    Returns:
        List of dictionaries with 'name' and 'value' keys
        
    Example:
        >>> fields = extract_pdf_fields('test.pdf')
        >>> print(fields)
        [{'name': 'Buyer Name', 'value': 'John Smith'}, ...]
    """
    fields = []
    
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            
            # Check if PDF has form fields
            if '/AcroForm' not in pdf_reader.trailer['/Root']:
                print(f"Warning: No AcroForm found in {pdf_path}")
                return fields
            
            # Get form fields
            form_fields = pdf_reader.get_fields()
            
            if not form_fields:
                print(f"Warning: No form fields found in {pdf_path}")
                return fields
            
            # Extract each field
            for field_name, field_data in form_fields.items():
                # Get field value
                field_value = field_data.get('/V', '')
                
                # Convert to string if needed
                if isinstance(field_value, bytes):
                    field_value = field_value.decode('utf-8', errors='ignore')
                elif field_value is None:
                    field_value = ''
                else:
                    field_value = str(field_value)
                
                # Clean field name (remove technical prefixes)
                clean_name = _clean_field_name(field_name)
                
                # Skip system fields
                if _is_system_field(clean_name):
                    continue
                
                fields.append({
                    'name': clean_name,
                    'value': field_value.strip()
                })
        
        print(f"✓ Extracted {len(fields)} fields from {os.path.basename(pdf_path)}")
        return fields
        
    except FileNotFoundError:
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")
    except Exception as e:
        raise Exception(f"Error extracting PDF fields: {str(e)}")


def _clean_field_name(field_name: str) -> str:
    """
    Clean technical field names to human-readable format.
    
    Examples:
        'P1_BuyerName_FLD' -> 'Buyer Name'
        'form1[0].buyer_email' -> 'Buyer Email'
    """
    # Remove common prefixes
    clean = field_name
    
    # Remove page prefixes (P1_, P2_, etc.)
    import re
    clean = re.sub(r'^P\d+[-_]', '', clean)
    
    # Remove form prefixes
    clean = re.sub(r'^form\d+\[\d+\]\.', '', clean)
    
    # Remove suffixes (_FLD, _CB, etc.)
    clean = re.sub(r'_FLD\[\d+\]$', '', clean)
    clean = re.sub(r'_CB\[\d+\]$', '', clean)
    clean = re.sub(r'_FLD$', '', clean)
    clean = re.sub(r'_CB$', '', clean)
    
    # Convert camelCase to spaces
    clean = re.sub(r'([a-z])([A-Z])', r'\1 \2', clean)
    
    # Replace underscores and hyphens with spaces
    clean = clean.replace('_', ' ').replace('-', ' ')
    
    # Title case
    clean = clean.title()
    
    return clean.strip()


def _is_system_field(field_name: str) -> bool:
    """Check if field is a system/internal field that should be skipped."""
    skip_keywords = ['readonly', 'endofform', 'hidden', 'system']
    field_lower = field_name.lower()
    
    return any(keyword in field_lower for keyword in skip_keywords)


def get_pdf_info(pdf_path: str) -> Dict[str, any]:
    """
    Get metadata about the PDF file.
    
    Returns:
        Dictionary with page count and form field count
    """
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            
            has_form = '/AcroForm' in pdf_reader.trailer.get('/Root', {})
            page_count = len(pdf_reader.pages)
            
            field_count = 0
            if has_form:
                fields = pdf_reader.get_fields()
                if fields:
                    field_count = len(fields)
            
            return {
                'filename': os.path.basename(pdf_path),
                'pages': page_count,
                'has_form_fields': has_form,
                'field_count': field_count
            }
    except Exception as e:
        return {
            'filename': os.path.basename(pdf_path),
            'error': str(e)
        }


if __name__ == '__main__':
    # Test dengan jj.pdf
    test_pdf = '../test_files/jj.pdf'
    
    if os.path.exists(test_pdf):
        print(f"\n=== Testing PDF Extractor ===")
        info = get_pdf_info(test_pdf)
        print(f"PDF Info: {info}")
        
        fields = extract_pdf_fields(test_pdf)
        print(f"\n=== Extracted Fields ({len(fields)}) ===")
        for field in fields[:10]:  # Show first 10
            print(f"  {field['name']}: {field['value'] or '(empty)'}")
        
        if len(fields) > 10:
            print(f"  ... and {len(fields) - 10} more fields")
    else:
        print(f"Test PDF not found: {test_pdf}")
