import json
import os
from typing import List, Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

class DataClient:
    """Utility class to read and query simulated JSON datasets for the Infrastructure Incident AI."""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), data_dir)
        self.incidents_file = os.path.join(self.data_dir, "incidents.json")
        self.datadog_logs_file = os.path.join(self.data_dir, "datadog_logs.json")
        self.knowledge_base_file = os.path.join(self.data_dir, "knowledge_base.json")
        
    def _read_json(self, file_path: str) -> List[Dict[str, Any]]:
        """Reusable helper to read and parse JSON files."""
        if not os.path.exists(file_path):
            logger.error(f"Data file not found: {file_path}")
            return []
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            logger.error(f"Error parsing JSON from {file_path}: {e}")
            return []
        except Exception as e:
            logger.error(f"Unexpected error reading {file_path}: {e}")
            return []

    # --- Incident Operations ---

    def get_all_incidents(self) -> List[Dict[str, Any]]:
        """Retrieve all incidents."""
        return self._read_json(self.incidents_file)

    def get_incident_by_id(self, incident_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve a specific incident by its ID."""
        incidents = self.get_all_incidents()
        for incident in incidents:
            if incident.get("id") == incident_id:
                return incident
        return None

    def get_incidents_by_priority(self, priority: str) -> List[Dict[str, Any]]:
        """Retrieve incidents matching a specific priority level (e.g. 'P1')."""
        incidents = self.get_all_incidents()
        return [inc for inc in incidents if inc.get("priority") == priority]
        
    def get_assigned_engineer(self, incident_id: str) -> Optional[str]:
        """Retrieve the assigned group or engineer for an incident."""
        incident = self.get_incident_by_id(incident_id)
        if incident:
            return incident.get("assigned_group")
        return None

    # --- Datadog Logs & Metrics Operations ---

    def get_logs_for_incident(self, incident_id: str) -> List[Dict[str, Any]]:
        """Retrieve logs related to a specific incident."""
        all_logs = self._read_json(self.datadog_logs_file)
        incident_logs = []
        for log in all_logs:
            if log.get("incident_id") == incident_id:
                incident_logs.extend(log.get("logs", []))
        return incident_logs

    def get_metrics_for_incident(self, incident_id: str) -> Dict[str, Any]:
        """Retrieve metrics telemetry for a specific incident."""
        all_logs = self._read_json(self.datadog_logs_file)
        for log in all_logs:
            if log.get("incident_id") == incident_id:
                return log.get("metrics", {})
        return {}
        
    def get_incident_timeline(self, incident_id: str) -> List[Dict[str, Any]]:
        """Reconstruct a timeline of events based on the logs for an incident."""
        logs = self.get_logs_for_incident(incident_id)
        # Sort logs by timestamp to create a chronological timeline
        timeline = sorted(logs, key=lambda x: x.get("timestamp", ""))
        return timeline

    # --- Knowledge Base Operations ---

    def search_knowledge_base(self, keyword: str) -> List[Dict[str, Any]]:
        """Search the knowledge base for a specific keyword in the issue title or description."""
        kb_entries = self._read_json(self.knowledge_base_file)
        results = []
        keyword_lower = keyword.lower()
        for entry in kb_entries:
            if (keyword_lower in entry.get("issue", "").lower() or 
                keyword_lower in str(entry.get("tags", [])).lower()):
                results.append(entry)
        return results
        
    def get_remediation_plan(self, incident_id: str) -> Optional[Dict[str, Any]]:
        """Find a remediation plan from the knowledge base based on the incident's service or title."""
        incident = self.get_incident_by_id(incident_id)
        if not incident:
            return None
            
        kb_entries = self._read_json(self.knowledge_base_file)
        service = incident.get("service", "").lower()
        
        # Exact match on service tags or partial match in issue name
        for entry in kb_entries:
            tags = [t.lower() for t in entry.get("tags", [])]
            if service in tags or service in entry.get("issue", "").lower():
                return {
                    "issue": entry.get("issue"),
                    "resolution": entry.get("resolution_steps", []),
                    "commands": entry.get("commands", [])
                }
        return None
