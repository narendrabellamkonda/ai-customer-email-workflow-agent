import json

def llm_classify(prompt):
    # Placeholder — replace with real LLM API call.
    text = prompt.lower()
    if 'invoice' in text:
        return 'invoice'
    if 'refund' in text or 'return' in text:
        return 'refund'
    if 'complaint' in text:
        return 'complaint'
    return 'request'

def llm_extract(prompt):
    # Placeholder output — replace with LLM extraction call and JSON parsing.
    # Return list of {'type','text','confidence'}
    sample = [{'type':'invoice_number','text':'INV-12345','confidence':0.9}]
    return sample
