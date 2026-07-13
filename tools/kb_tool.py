import json
from config import KB_FILE

def _load_kb() -> list[dict]:
    """Internal function to load the knowledge base."""
    with open(KB_FILE, 'r') as f:
        return json.load(f)

def search_solution(keyword: str) -> list[dict] | dict:
    """Search the knowledge base for solutions using a keyword."""
    kb = _load_kb()
    results = []
    keyword_lower = keyword.lower()
    for entry in kb:
        if keyword_lower in entry['incident_keyword'].lower() or \
           keyword_lower in entry['root_cause'].lower() or \
           keyword_lower in entry['resolution'].lower():
            results.append(entry)
    return results if results else {"message": "No matching knowledge base articles found."}

