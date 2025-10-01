# verifier.py
from typing import Dict, Any

def compute_threshold(estimate: float, abs_thr: float = 10.0, pct_thr: float = 0.05) -> float:
    return max(abs_thr, estimate * pct_thr)

def summarize_notes(eob: dict) -> list:
    legend = eob.get("note_legend", {})
    acc = {}
    for line in eob["service_lines"]:
        for code in line.get("note_refs", []):
            if code not in acc:
                acc[code] = {"lines": [], "reason": legend.get(code, "")}
            acc[code]["lines"].append(line["code"])
    return [{"code": c, "lines": v["lines"], "reason": v["reason"]} for c, v in acc.items()]

def verify_claim(estimate: float, eob: Dict[str, Any]) -> Dict[str, Any]:
    actual = eob["totals"].get("patient_responsibility", 0.0)
    insurance_paid = eob["totals"].get("plan_paid", 0.0)

    thr = compute_threshold(estimate)
    delta = round(actual - estimate, 2)
    status = "CHECKS_OUT" if abs(delta) <= thr else "DOES_NOT_CHECK_OUT"

    return {
        "estimate_vs_actual": {
            "estimated_patient_responsibility": estimate,
            "actual_patient_responsibility": actual,
            "delta": delta,
            "threshold": thr,
            "status": status
        },
        "insurance_paid": insurance_paid,
        "notes_summary": summarize_notes(eob)
    }
