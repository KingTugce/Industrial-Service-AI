"""Synthetic demo only. Not a machinery diagnostic or safety system."""
import re

CATALOG = {('DEMO-P100', 'filter'): {'source': 'SYNTHETIC-CATALOG-001', 'part': 'DEMO-F01', 'unit_cents': 4500}}
HAZARD = re.compile(r'\b(smok\w*|fire|sparks?|shock\w*|burn\w*|leak\w*|jam\w*|guard\w*|injur\w*|overheat\w*|pressure|explos\w*)\b', re.I)

def intake(model: str, request: str, part: str, quantity: int, *, safety_reviewed: bool = False) -> dict:
    base = {'synthetic': True, 'send_allowed': False, 'currency': 'USD'}
    if HAZARD.search(request) or safety_reviewed is not True:
        return {**base, 'status': 'escalate', 'message': 'Do not attempt troubleshooting. Refer to qualified personnel and site safety procedures.'}
    if type(quantity) is not int or not 1 <= quantity <= 100:
        return {**base, 'status': 'clarify', 'message': 'Confirm quantity (1–100).'}
    item = CATALOG.get((model.strip().upper(), part.strip().lower()))
    if not item:
        return {**base, 'status': 'clarify', 'message': 'No matching catalog record. Confirm model and part with authorized staff.'}
    return {**base, 'status': 'pending_human_approval', 'source': item['source'], 'part': item['part'], 'quantity': quantity, 'unit_cents': item['unit_cents'], 'subtotal_cents': quantity * item['unit_cents'], 'message': 'Illustrative subtotal only; not a valid commercial offer.'}

if __name__ == '__main__':
    import json
    print(json.dumps(intake('DEMO-P100', 'Routine replacement request', 'filter', 2, safety_reviewed=True), indent=2))
