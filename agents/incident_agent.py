from google.adk import Agent
from tools.incident_tool import get_all_incidents, get_incident, get_priority_incidents
from tools.html_renderer import render_incident_dashboard, render_incident_details

def show_all_incidents() -> str:
    """Show all incidents in a dashboard. Returns HTML."""
    incidents = get_all_incidents()
    return render_incident_dashboard(incidents, "All Incidents Dashboard")

def show_incident(incident_id: str) -> str:
    """Show details for a specific incident by ID. Returns HTML."""
    incident = get_incident(incident_id)
    if "error" in incident:
        return f"<div class='alert alert-danger'>{incident['error']}</div>"
    return render_incident_details(incident)

def show_priority_incidents(priority: str) -> str:
    """Show incidents filtered by priority (e.g., P1, P2). Returns HTML."""
    incidents = get_priority_incidents(priority)
    return render_incident_dashboard(incidents, f"{priority} Incidents")

def search_incidents(keyword: str) -> str:
    """Search active incidents by keyword. Returns HTML."""
    incidents = get_all_incidents()
    filtered = [inc for inc in incidents if keyword.lower() in inc['title'].lower() or keyword.lower() in inc['service'].lower()]
    return render_incident_dashboard(filtered, f"Search Results for '{keyword}'")

incident_agent = Agent(
    name="incident_agent",
    instruction="""You handle incident-related requests. 
Your responsibilities include listing, searching, filtering, and showing details of incidents.
You MUST call the appropriate tool for the user's query and return its exact HTML output.
DO NOT modify the HTML output or return plain text. Everything must be HTML.""",
    model="gemini-2.5-flash",
    tools=[show_all_incidents, show_incident, show_priority_incidents, search_incidents]
)

