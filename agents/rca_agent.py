import json
from google.adk import Agent
from tools.incident_tool import get_incident
from tools.datadog_tool import get_logs, get_metrics
from tools.html_renderer import render_rca
from pydantic import BaseModel
from typing import List

class ScoreBreakdown(BaseModel):
    name: str
    value: str

class Hypothesis(BaseModel):
    rank: int
    hypothesis: str
    confidence: str
    score_breakdown: List[ScoreBreakdown]
    supporting_evidence: str
    architecture_components: List[str]

def generate_rca_report(incident_id: str, hypotheses: List[Hypothesis]) -> str:
    """Renders the detailed RCA HTML table with multiple hypotheses and confidence scores."""
    rca_data = {
        "incident_id": incident_id,
        "hypotheses": [hyp.model_dump() if hasattr(hyp, 'model_dump') else hyp.dict() for hyp in hypotheses]
    }
    return render_rca(rca_data)

def fetch_incident_context(incident_id: str) -> str:
    """Fetches the incident details, logs, and metrics for analysis as JSON string."""
    incident = get_incident(incident_id)
    logs = get_logs(incident_id)
    metrics = get_metrics(incident_id)
    return json.dumps({
        "incident": incident,
        "logs": logs,
        "metrics": metrics
    })

rca_agent = Agent(
    name="rca_agent",
    instruction="""You perform Root Cause Analysis by investigating Datadog logs and metrics.
You MUST ONLY output HTML.
Follow this EXACT format to output a clean, dark-themed HTML layout.
Do NOT output markdown. Do NOT wrap in ```html.

<div style="background-color: #1e1e1e; color: #d4d4d4; padding: 15px; border-radius: 8px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
  <h3 style="color: #4ec9b0; margin-top: 0; border-bottom: 1px solid #333; padding-bottom: 10px;">Root Cause Analysis</h3>
  <table style="width: 100%; border-collapse: collapse; margin-top: 15px;">
    <tbody>
      <tr><td style="padding: 10px; border: 1px solid #333; background-color: #252526; font-weight: bold; width: 150px; color: #569cd6;">Hypothesis</td><td style="padding: 10px; border: 1px solid #333;">{hypothesis}</td></tr>
      <tr><td style="padding: 10px; border: 1px solid #333; background-color: #252526; font-weight: bold; color: #569cd6;">Confidence Score</td><td style="padding: 10px; border: 1px solid #333; font-weight: bold; color: #ce9178;">{confidence}%</td></tr>
      <tr><td style="padding: 10px; border: 1px solid #333; background-color: #252526; font-weight: bold; color: #569cd6;">Key Findings</td><td style="padding: 10px; border: 1px solid #333;">{findings}</td></tr>
    </tbody>
  </table>
</div>
""",
    model="gemini-2.5-flash",
    tools=[fetch_incident_context, generate_rca_report]
)
