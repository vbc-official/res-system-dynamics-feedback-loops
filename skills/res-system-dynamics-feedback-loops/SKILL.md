---
name: res-system-dynamics-feedback-loops
description: >-
  Use when: Diagnosing chronic organizational, product growth, or operational problems that resist linear 'push harder' fixes. Maps causal loop diagrams, stocks, flows, time delays, reinforcing spirals, and balancing limits to diagnose non-linear behavior and identify high-leverage system interventions. Produces: Structured causal loop diagram (text/Mermaid) with explicit + / - polarities. | Kích hoạt khi cần: Mô hình hóa vòng phản hồi tăng cường và cân bằng trong hệ thống phức hợp - Vẽ sơ đồ vòng nhân quả, tích trữ, dòng chảy, độ trễ thời gian và giới hạn cân bằng để chẩn đoán hành vi phi tuyến và tìm điểm đòn bẩy can thiệp hiệu quả nhất..
---

# Modeling Reinforcing and Balancing Feedback Loops in Complex Systems (Mô hình hóa vòng phản hồi tăng cường và cân bằng trong hệ thống phức hợp)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Research, Learning & Critical Thinking | **Repository:** `vbc-official/res-system-dynamics-feedback-loops`
> **VI Summary:** Vẽ sơ đồ vòng nhân quả, tích trữ, dòng chảy, độ trễ thời gian và giới hạn cân bằng để chẩn đoán hành vi phi tuyến và tìm điểm đòn bẩy can thiệp hiệu quả nhất.

## 1. When to Use / Khi nào kích hoạt
- Diagnosing chronic organizational, product growth, or operational problems that resist linear 'push harder' fixes.
- Understanding why a metric suddenly plateaued, oscillated, or entered a runaway death spiral.
- Designing growth flywheels, marketplace liquidity loops, or operational capacity controls.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Structure Drives Behavior: Recurring patterns (oscillation, overshoot, runaway growth) emerge from feedback structure, not isolated events.
- Stocks, Flows, and Delays: Distinguish accumulations (stocks) from rates of change (flows), and explicitly model time delays that cause overshoot.
- Meadows Leverage Hierarchy: Shifting goals, feedback rules, and information flows outperforms tweaking surface parameters.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **System & Problem Behavior** | Description of the system and the observed trend (e.g., growth stalling, backlog oscillating, churn accelerating). |
| **Key Variables** | Primary stocks (users, cash, inventory, tech debt) and flows (signups, churn, hiring, bug rate). |
| **Known Delays** | Lag times between action and effect (e.g., hiring ramp time, enterprise sales cycle, infrastructure scaling). |
| **Intervention Constraints** | Levers the team can realistically pull versus external constraints. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
### Step 1: Identify Core Stocks and Flows
  - List the critical accumulations (stocks) and the inflows/outflows changing them over time.
  - Specify units and polarities (+ same direction, - opposite direction) for each causal link.

### Step 2: Map Reinforcing (R) and Balancing (B) Loops
  - Trace closed causal loops and label each as Reinforcing (even number of '-' links: virtuous or vicious spiral) or Balancing (odd number of '-' links: goal-seeking or limiting).
  - Identify which loop currently dominates system behavior.

### Step 3: Locate Time Delays and System Archetypes
  - Mark significant delays between cause and effect that can trigger oscillation or overshoot-and-collapse.
  - Match against classic archetypes (Limits to Growth, Shifting the Burden, Fixes That Fail, Tragedy of the Commons).

### Step 4: Find High-Leverage Intervention Points
  - Avoid pushing harder on a constrained reinforcing loop without relieving the limiting balancing loop.
  - Target high-leverage shifts: shortening delays, adding missing information feedback, or changing misaligned incentives.

### Step 5: Validate Against Unintended Side Effects
  - Trace how each proposed intervention affects secondary loops.
  - Define leading metrics to monitor whether the intended loop shift is taking hold.

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Loop Polarity Rule: Count the negative ('-') causal links around a closed loop; even count = Reinforcing (R), odd count = Balancing (B).
- Limits-to-Growth Rule: Never try to fix a plateauing growth flywheel by pouring more fuel into the R-loop; identify and weaken the B-loop constraint.
- Delay-Oscillation Warning: Aggressive corrective action on a stock with a long feedback delay guarantees overshoot.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Mistaking linear correlation for closed-loop causality.
- [!] Ignoring time delays, leading teams to over-correct before earlier actions take effect.
- [!] Applying 'Fixes That Fail' that relieve a symptom short-term while weakening the fundamental capability long-term.

### Verification Checklist
- [ ] Structured causal loop diagram (text/Mermaid) with explicit + / - polarities.
- [ ] Inventory of Reinforcing (R) and Balancing (B) loops with delay markers.
- [ ] System archetype diagnosis explaining current behavior.
- [ ] Prioritized high-leverage interventions and monitoring metrics.
