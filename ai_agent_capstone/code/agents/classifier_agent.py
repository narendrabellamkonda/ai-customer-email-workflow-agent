from tools.nlp_tools import llm_classify

def classify_email(subject, body):
    s = (subject or '').lower()
    b = (body or '').lower()
    if 'invoice' in s or 'invoice' in b:
        return 'invoice'
    if 'refund' in b or 'return' in b:
        return 'refund'
    if 'complaint' in b or 'complaint' in s or 'wrong' in b:
        return 'complaint'
    # fallback LLM (placeholder)
    return llm_classify(f"Subject: {subject}\nBody: {body}")
