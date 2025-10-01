# pdf_parser.py
import pdfplumber
import re

def parse_eob(pdf_path: str) -> dict:
    """
    Parse the insurance EOB PDF into a normalized JSON structure.
    NOTE: This is a skeleton; table/regex parsing will need tuning per insurer format.
    """

    service_lines = []
    totals = {}
    note_legend = {}

    with pdfplumber.open(pdf_path) as pdf:
        text = "\n".join(page.extract_text() or "" for page in pdf.pages)

    # ---- Example heuristics ----
    # Extract lines with "see note XX"
    for match in re.finditer(r"(?P<code>D\d{4}) .*? see note (?P<note>[A-Z]{2})", text):
        service_lines.append({
            "code": match.group("code"),
            "plan_covered": 0.0,
            "patient_responsibility": 0.0,
            "note_refs": [match.group("note")]
        })

    # Extract totals (dummy regex, adapt to real layout)
    m = re.search(r"Plan Paid\s+\$?(\d+\.\d{2})", text)
    if m: totals["plan_paid"] = float(m.group(1))

    m = re.search(r"Patient Responsibility\s+\$?(\d+\.\d{2})", text)
    if m: totals["patient_responsibility"] = float(m.group(1))

    # Extract note legend at bottom (e.g., "NT = Not covered...")
    for line in text.splitlines():
        if re.match(r"^[A-Z]{2}\s*=", line):
            code, reason = line.split("=", 1)
            note_legend[code.strip()] = reason.strip()

    return {
        "service_lines": service_lines,
        "totals": totals,
        "note_legend": note_legend
    }
