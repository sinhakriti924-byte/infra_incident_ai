import os
from jinja2 import Environment, FileSystemLoader
from config import TEMPLATES_DIR

env = Environment(loader=FileSystemLoader(TEMPLATES_DIR))

def render_incident_dashboard(incidents: list[dict], title: str = "Incident Dashboard") -> str:
    """Renders the incident dashboard HTML template."""
    template = env.get_template('dashboard.html')
    return template.render(incidents=incidents, title=title)

def render_incident_details(incident: dict) -> str:
    """Renders the single incident details HTML template."""
    template = env.get_template('incident.html')
    return template.render(incident=incident)

def render_rca(rca_data: dict) -> str:
    """Renders the RCA HTML template."""
    template = env.get_template('rca.html')
    return template.render(rca=rca_data)

def render_remediation(remediation_data: dict) -> str:
    """Renders the Remediation HTML template."""
    template = env.get_template('remediation.html')
    return template.render(remediation=remediation_data)

def render_closure(closure_data: dict) -> str:
    """Renders the Incident Closure HTML template."""
    template = env.get_template('closure.html')
    return template.render(closure=closure_data)

