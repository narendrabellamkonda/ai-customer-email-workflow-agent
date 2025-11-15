def assign_task(email, intent, entities):
    # Simple assignment rules for demo
    if intent == 'invoice':
        return {'assigned_to': 'accounts@company.com', 'reason': 'invoice processing'}
    if intent in ('refund', 'complaint'):
        return {'assigned_to': 'support@company.com', 'reason': 'customer issue'}
    return {'assigned_to': 'ops@company.com', 'reason': 'general request'}
