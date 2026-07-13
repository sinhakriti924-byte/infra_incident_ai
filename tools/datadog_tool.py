import json
from config import DATADOG_LOGS_FILE

def _load_datadog_data() -> dict:
    """Internal function to load Datadog dummy data."""
    with open(DATADOG_LOGS_FILE, 'r') as f:
        return json.load(f)

def get_logs(incident_id: str) -> list[str] | dict:
    """Retrieve monitoring logs for a specific incident."""
    data = _load_datadog_data()
    incident_data = data.get(incident_id)
    if incident_data and "logs" in incident_data:
        return incident_data["logs"]
    return {"error": "Logs not found for this incident"}

def get_metrics(incident_id: str) -> dict:
    """Retrieve monitoring metrics for a specific incident."""
    data = _load_datadog_data()
    incident_data = data.get(incident_id)
    if incident_data and "metrics" in incident_data:
        return incident_data["metrics"]
    return {"error": "Metrics not found for this incident"}

