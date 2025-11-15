from tools.nlp_tools import llm_extract

def extract_entities(body):
    # Simple rule-based extraction with LLM fallback
    ents = []
    if not body:
        return ents
    if 'INV-' in body:
        start = body.find('INV-')
        inv = body[start:start+12].split()[0]
        ents.append({'type':'invoice_number','text':inv,'confidence':0.95})
    # fallback: ask LLM to extract structured entities
    if not ents:
        prompt = f"Extract entities invoice_number, amount, order_id, dates from this text:\n{body}"
        ents = llm_extract(prompt)
    return ents
