# Information Security Risk Management Policy

| | |
|---|---|
| **Document ID** | D-03 / POL-003 |
| **Owner** | Security Lead (CISO function) |
| **Approved by** | Security Steering Committee |
| **Version** | 2.0 |
| **Effective date** | 2026-02-15 |
| **Next review** | 2027-02-15 |
| **Classification** | Internal |
| **ISO 27001 clauses** | 6.1.2, 6.1.3, 8.2, 8.3 |

> Sample ISMS policy for the fictional **Sightline** platform. Synthetic content.
> Defines the method used to produce the [risk register](../risk_register.xlsx).

## 1. Purpose

Establish a consistent, repeatable process to identify, analyse, evaluate, and treat
information security risks to the Sightline platform, satisfying ISO/IEC 27001:2022
Clause 6.1.

## 2. Risk assessment methodology

Risk is assessed on a **5×5 matrix**:

```
Risk score = Likelihood (1–5) × Impact (1–5)   →   1..25
```

**Likelihood:** 1 Rare · 2 Unlikely · 3 Possible · 4 Likely · 5 Almost certain
**Impact:** 1 Insignificant · 2 Minor · 3 Moderate · 4 Major · 5 Severe
(impact weighs exposure of Restricted personal data most heavily).

Each risk is scored **inherent** (before current controls) and **residual** (after
current controls).

### Risk acceptance criteria (risk appetite)

| Residual band | Score | Decision authority |
|---|---|---|
| **Low** | 1–4 | Accepted by risk owner |
| **Medium** | 5–9 | Accepted by Security Lead; monitored |
| **High** | 10–14 | Treatment required; Steering Committee informed |
| **Critical** | 15–25 | Treatment required urgently; Steering Committee approval to operate |

The organization does **not** accept residual risks of High or Critical without a
time-bound treatment plan.

## 3. Risk treatment options

| Option | Meaning |
|---|---|
| **Modify** | Apply or strengthen controls to reduce likelihood/impact. |
| **Retain** | Accept the risk within appetite, with sign-off. |
| **Share** | Transfer via insurance or contract. |
| **Avoid** | Eliminate the activity causing the risk. |

Selected controls are reflected in the Statement of Applicability; treatment actions are
tracked in the [POA&M](../reports/poam.xlsx).

## 4. Process and cadence

1. **Identify** assets, threats, and vulnerabilities.
2. **Analyse** inherent risk; record existing controls.
3. **Evaluate** residual risk against acceptance criteria.
4. **Treat** — select option and controls; assign owner and date.
5. **Monitor & review** — the risk register is reviewed at least **quarterly** and after
   significant change or major incident.

## 5. Roles

- **Risk owners** — accountable for their risks and treatment.
- **Security Lead** — maintains the register and method; reports risk status to the
  Steering Committee.
- **Steering Committee** — sets risk appetite; approves High/Critical operating risk.

## 6. Review

Reviewed at least annually and on significant change to the business or threat landscape.
