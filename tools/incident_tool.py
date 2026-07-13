import json
from config import INCIDENTS_FILE

def _load_incidents() -> list[dict]:
    """Internal function to load incidents from JSON file."""
    with open(INCIDENTS_FILE, 'r') as f:
        return json.load(f)

def get_all_incidents() -> list[dict]:
    """Retrieve a list of all active incidents."""
    return _load_incidents()

def get_incident(incident_id: str) -> dict:
    """Retrieve details for a specific incident by its ID."""
    incidents = _load_incidents()
    for inc in incidents:
        if inc['id'] == incident_id:
            return inc
    return {"error": "Incident not found"}

def get_priority_incidents(priority: str) -> list[dict]:
    """Retrieve incidents filtered by priority (e.g., 'P1', 'P2')."""
    incidents = _load_incidents()
    return [inc for inc in incidents if inc['priority'].upper() == priority.upper()]

