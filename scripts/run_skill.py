#!/usr/bin/env python3
"""Python runner and input validator for res-system-dynamics-feedback-loops."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "466",
  "slug": "res-system-dynamics-feedback-loops",
  "title": "Modeling Reinforcing and Balancing Feedback Loops in Complex Systems",
  "description": "Maps causal loop diagrams, stocks, flows, time delays, reinforcing spirals, and balancing limits to diagnose non-linear behavior and identify high-leverage system interventions.",
  "category": "Research, Learning & Critical Thinking",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "System & Problem Behavior",
      "detail": "Description of the system and the observed trend (e.g., growth stalling, backlog oscillating, churn accelerating)."
    },
    {
      "field": "Key Variables",
      "detail": "Primary stocks (users, cash, inventory, tech debt) and flows (signups, churn, hiring, bug rate)."
    },
    {
      "field": "Known Delays",
      "detail": "Lag times between action and effect (e.g., hiring ramp time, enterprise sales cycle, infrastructure scaling)."
    },
    {
      "field": "Intervention Constraints",
      "detail": "Levers the team can realistically pull versus external constraints."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Identify Core Stocks and Flows",
      "actions": [
        "List the critical accumulations (stocks) and the inflows/outflows changing them over time.",
        "Specify units and polarities (+ same direction, - opposite direction) for each causal link."
      ]
    },
    {
      "stepTitle": "Map Reinforcing (R) and Balancing (B) Loops",
      "actions": [
        "Trace closed causal loops and label each as Reinforcing (even number of '-' links: virtuous or vicious spiral) or Balancing (odd number of '-' links: goal-seeking or limiting).",
        "Identify which loop currently dominates system behavior."
      ]
    },
    {
      "stepTitle": "Locate Time Delays and System Archetypes",
      "actions": [
        "Mark significant delays between cause and effect that can trigger oscillation or overshoot-and-collapse.",
        "Match against classic archetypes (Limits to Growth, Shifting the Burden, Fixes That Fail, Tragedy of the Commons)."
      ]
    },
    {
      "stepTitle": "Find High-Leverage Intervention Points",
      "actions": [
        "Avoid pushing harder on a constrained reinforcing loop without relieving the limiting balancing loop.",
        "Target high-leverage shifts: shortening delays, adding missing information feedback, or changing misaligned incentives."
      ]
    },
    {
      "stepTitle": "Validate Against Unintended Side Effects",
      "actions": [
        "Trace how each proposed intervention affects secondary loops.",
        "Define leading metrics to monitor whether the intended loop shift is taking hold."
      ]
    }
  ],
  "rules": [
    "Loop Polarity Rule: Count the negative ('-') causal links around a closed loop; even count = Reinforcing (R), odd count = Balancing (B).",
    "Limits-to-Growth Rule: Never try to fix a plateauing growth flywheel by pouring more fuel into the R-loop; identify and weaken the B-loop constraint.",
    "Delay-Oscillation Warning: Aggressive corrective action on a stock with a long feedback delay guarantees overshoot."
  ],
  "pitfalls": [
    "Mistaking linear correlation for closed-loop causality.",
    "Ignoring time delays, leading teams to over-correct before earlier actions take effect.",
    "Applying 'Fixes That Fail' that relieve a symptom short-term while weakening the fundamental capability long-term."
  ],
  "checklist": [
    "Structured causal loop diagram (text/Mermaid) with explicit + / - polarities.",
    "Inventory of Reinforcing (R) and Balancing (B) loops with delay markers.",
    "System archetype diagnosis explaining current behavior.",
    "Prioritized high-leverage interventions and monitoring metrics."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
