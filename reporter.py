# reporter.py
import json
from typing import Dict

def save_json(report: Dict, path: str):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

def generate_html(report: Dict, path: str):
    status = report["estimate_vs_actual"]["status"]
    est = report["estimate_vs_actual"]["estimated_patient_responsibility"]
    act = report["estimate_vs_actual"]["actual_patient_responsibility"]
    delta = report["estimate_vs_actual"]["delta"]
    ins = report["insurance_paid"]

    html = f"""
    <html>
    <head><style>
      body {{ font-family: Arial, sans-serif; }}
      .status {{ font-size: 20px; font-weight: bold; }}
      .good {{ color: green; }}
      .bad {{ color: red; }}
    </style></head>
    <body>
      <h2>Settlement Verification Report</h2>
      <p class="status {'good' if status=='CHECKS_OUT' else 'bad'}">
        {status} (Δ = {delta})
      </p>
      <ul>
        <li>Estimated Patient Responsibility: ${est}</li>
        <li>Actual Patient Responsibility: ${act}</li>
        <li>Insurance Paid: ${ins}</li>
      </ul>
      <h3>Notes</h3>
      <ul>
    """
    for note in report["notes_summary"]:
        html += f"<li><b>{note['code']}</b>: {note['reason']} (lines: {', '.join(note['lines'])})</li>"
    html += "</ul></body></html>"

    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
