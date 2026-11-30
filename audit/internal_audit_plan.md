# ISMS Internal Audit Programme & Plan

| | |
|---|---|
| **Document ID** | D-11 / AUD-PLAN-2026 |
| **Owner** | Security Lead (audit programme manager) |
| **Lead auditor** | Internal audit lead (independent of audited areas) |
| **Version** | 1.0 |
| **Approved** | 2026-10-05 |
| **ISO 27001 clause** | 9.2 (Internal audit) |

> Sample internal audit programme for the fictional **Sightline** ISMS. Establishing this
> programme closes the Clause 9.2 nonconformity identified in the readiness assessment.

## 1. Purpose

Provide independent assurance that the ISMS (a) conforms to ISO/IEC 27001:2022 and the
organization's own requirements, and (b) is effectively implemented and maintained.

## 2. Audit programme (annual)

| Cycle | Window | Scope | Lead |
|---|---|---|---|
| **IA-2026-01** | Oct–Nov 2026 | Full ISMS (Clauses 4–10) + all applicable Annex A controls | Internal audit lead |
| IA-2027-01 | Pre-Stage 2 (Feb 2027) | Follow-up on findings + high-risk controls | Internal audit lead |
| IA-2027-02 | H2 2027 | Rolling re-audit of a control sample | Internal audit lead |

Audit frequency is risk-based: high-risk areas (privileged access, data handling,
continuity) are audited at least annually; others on a rolling basis.

## 3. Independence and objectivity

Auditors do not audit their own work. The internal audit lead is independent of
engineering operations and reports findings to the Security Steering Committee.

## 4. Criteria, scope, and method

- **Criteria:** ISO/IEC 27001:2022 (Clauses 4–10 and Annex A), internal policies, the
  Statement of Applicability, and applicable legal/contractual requirements.
- **Scope:** the full ISMS scope (Sightline platform, AWS environment, corporate office,
  personnel, suppliers).
- **Method:** document review, interviews, configuration/evidence inspection, and
  sampling. Evidence is recorded against the [audit checklist](internal_audit_checklist.md).

## 5. Classification of findings

| Finding | Meaning |
|---|---|
| **Major nonconformity** | ISMS requirement not met, with significant risk or systemic failure. |
| **Minor nonconformity** | Isolated lapse not meeting a requirement. |
| **Opportunity for improvement (OFI)** | Conforms, but could be strengthened. |
| **Conformity** | Requirement met with evidence. |

## 6. Reporting and follow-up

Findings are recorded in the [internal audit report](internal_audit_report.md), assigned
owners and due dates in the [POA&M](../reports/poam.xlsx), and reviewed at the
[management review](management_review.md). Nonconformities require corrective action and
verification of closure.

## 7. Records

Audit plans, checklists, evidence, and reports are retained per the records-retention
schedule as ISMS documented information (Clause 9.2 e).
