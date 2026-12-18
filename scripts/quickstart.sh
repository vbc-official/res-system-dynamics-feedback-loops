#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="466"
SKILL_SLUG="res-system-dynamics-feedback-loops"
REPO_URL="https://github.com/vbc-official/res-system-dynamics-feedback-loops.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "System & Problem Behavior" "Description of the system and the observed trend (e.g., growth stalling, backlog oscillating, churn accelerating)."
  printf '  - %s: %s\n' "Key Variables" "Primary stocks (users, cash, inventory, tech debt) and flows (signups, churn, hiring, bug rate)."
  printf '  - %s: %s\n' "Known Delays" "Lag times between action and effect (e.g., hiring ramp time, enterprise sales cycle, infrastructure scaling)."
  printf '  - %s: %s\n' "Intervention Constraints" "Levers the team can realistically pull versus external constraints."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Structured causal loop diagram (text/Mermaid) with explicit + / - polarities."
  printf '%s\n' "2. [ ] Inventory of Reinforcing (R) and Balancing (B) loops with delay markers."
  printf '%s\n' "3. [ ] System archetype diagnosis explaining current behavior."
  printf '%s\n' "4. [ ] Prioritized high-leverage interventions and monitoring metrics."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
