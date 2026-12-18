import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
