# ISMS Internal Audit Report — IA-2026-01

| | |
|---|---|
| **Document ID** | D-11 / AUD-RPT-2026-01 |
| **Audit** | IA-2026-01 · Full ISMS (Clauses 4–10 + Annex A) |
| **Lead auditor** | Internal audit lead (independent) |
| **Audit dates** | 12 Oct – 20 Nov 2026 |
| **Distribution** | Security Steering Committee, process owners |
| **ISO 27001 clause** | 9.2 |

> Sample internal audit report for the fictional **Sightline** ISMS. Synthetic content.

## 1. Executive summary

The ISMS is **established and broadly effective**, with strong technical and people
controls, but is **not yet fully conformant** and is not ready for certification without
remediation. The audit found **no major nonconformities**, **7 minor nonconformities**,
and **5 opportunities for improvement** against the management-system clauses, plus
**32 Annex A control gaps** (1 Critical, 7 High, 13 Medium, 11 Low) confirmed through
control testing.

The most significant issues are operational rather than structural: production personal
data used in non-production (Critical), privilege governance and vulnerability-remediation
discipline (High), unvalidated disaster recovery (High), and the absence — now corrected —
of an internal audit programme and a formal management review (Clause 9).

**Opinion:** the ISMS is on a credible path to certification. With the Wave 1 corrective
actions closed and a management review held, the organization should be ready for the
Stage 1 audit in January 2027.

## 2. Scope and method

Full ISMS scope per the [audit plan](internal_audit_plan.md). Method: document review,
interviews with process owners, configuration and evidence inspection, and sampling,
recorded on the [audit checklist](internal_audit_checklist.md).

## 3. Findings — management-system clauses

| Ref | Clause | Finding | Classification |
|---|---|---|---|
| NC-01 | 6.1.3 | Risk treatment plan has open high-priority actions | Minor |
| NC-02 | 6.2 | Security objectives lack a complete measurement plan | Minor |
| NC-03 | 8.2 | Periodic risk-reassessment cadence not enforced | Minor |
| NC-04 | 8.3 | Several risk treatments still in progress | Minor |
| NC-05 | 9.1 | Monitoring & measurement not yet formalized end-to-end | Minor |
| NC-06 | 9.3 | ISO-aligned management review not yet conducted | Minor |
| NC-07 | 7.5 | Information labelling not operational (links to A.5.13) | Minor |
| OFI-01..05 | 4.4, 7.2, 7.5, 10.1 | Maturity improvements (see checklist) | OFI |

## 4. Findings — Annex A controls

Control testing confirmed the gap profile in the control assessment. The audit-blocking
set (Critical/High) is:

| Control | Gap | Risk |
|---|---|---|
| A.8.33 Test information | Production PII in staging without masking | **Critical** |
| A.8.11 Data masking | No masking in non-production | High |
| A.5.18 Access rights | No enforced quarterly access recertification | High |
| A.8.8 Technical vulnerabilities | Remediation SLA missed for ~35% of findings | High |
| A.8.2 Privileged access | Standing admin; no JIT / session logging | High |
| A.8.29 Security testing | No DAST / release security gate | High |
| A.5.29 Security during disruption | BCP unratified; untested | High |
| A.5.30 ICT readiness for BC | RTO/RPO never validated by failover test | High |

Full detail: [control workbook](../control_assessment_workbook.xlsx) and
[audit readiness report](../reports/audit_readiness_report.md).

## 5. Positive observations

Strong identity & access foundations (SSO + phishing-resistant MFA, no standing shared
admin), encryption in transit and at rest with managed keys, centralized integrity-
protected logging, tested backups and Multi-AZ redundancy, and mature people controls
(screening, onboarding/offboarding, 96% training completion).

## 6. Corrective action and follow-up

All nonconformities and control gaps are entered in the [POA&M](../reports/poam.xlsx) with
owners and dates. Corrective actions will be verified in audit IA-2027-01 before Stage 2.
Closure of Wave 1 (Critical/High) is required before the Stage 1 audit.

## 7. Conclusion

No major nonconformities. The ISMS is suitable, adequate, and improving. Management review
and Wave 1 remediation are the critical path to certification readiness.

*Auditor sign-off: Internal audit lead · 20 Nov 2026*
