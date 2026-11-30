# ISMS Management Review — Minutes

| | |
|---|---|
| **Document ID** | D-12 / MR-2026-02 |
| **Meeting** | ISMS Management Review (H2 2026) |
| **Date** | 2026-11-27 |
| **Chair** | CTO |
| **Attendees** | CEO, CTO, Security Lead, DPO, VP Engineering, Platform Lead, SRE Lead, Legal & Compliance |
| **ISO 27001 clause** | 9.3 |

> Sample management-review minutes for the fictional **Sightline** ISMS. Conducting this
> review addresses the Clause 9.3 gap identified in the internal audit.

## 1. Purpose

Top management's review of the ISMS for continuing suitability, adequacy, and
effectiveness, covering all inputs required by ISO/IEC 27001:2022 Clause 9.3.2 and
producing the decisions required by 9.3.3.

## 2. Review inputs (9.3.2)

### a) Status of actions from previous reviews
Prior improvement actions largely progressing; DR failover test and access-review
automation still open.

### b) Changes in external/internal issues
New public-sector prospect requires a NIST 800-53 crosswalk (delivered). Expanded EU
customer base raises GDPR focus. ML-driven ETA feature introduces AI-governance
considerations (ISO/IEC 42001 noted for roadmap).

### c) Feedback on information security performance

| Indicator | Result | Trend |
|---|---|---|
| Weighted ISMS compliance | 78.7% | ↑ |
| MFA coverage | 100% | → |
| Critical-vuln SLA adherence | ~65% | ↑ (below target) |
| Awareness training completion | 96% | → |
| Backup restore tests | Monthly, passing | → |
| Nonconformities (internal audit) | 7 minor, 0 major | first audit |

See the [security metrics report](../reports/security_metrics_report.md).

### d) Results of risk assessment and treatment
20 risks assessed; residual profile reduced by current controls. No Critical residual
risks accepted; High residual items have time-bound treatment (POA&M).

### e) Internal audit results
First internal audit (IA-2026-01) completed: 0 major, 7 minor nonconformities, 5 OFIs,
and 32 Annex A control gaps confirmed.

### f) Opportunities for improvement
Formalize measurement plan; role-based secure-dev training; data labelling; DLP;
evidence-handling procedure.

## 3. Decisions and actions (9.3.3)

| # | Decision / action | Owner | Due |
|---|---|---|---|
| MR-01 | Approve and fund the Wave 1 remediation (Critical/High gaps) | CEO / CTO | Dec 2026 |
| MR-02 | Purge production PII from non-production; stand up masked data | VP Engineering | Nov 2026 |
| MR-03 | Execute full DR failover game-day; validate RTO/RPO | SRE Lead | Dec 2026 |
| MR-04 | Implement quarterly access recertification | Platform Lead | Nov 2026 |
| MR-05 | Finalize security objectives & measurement plan | Security Lead | Jan 2027 |
| MR-06 | Schedule ISO 27001 Stage 1 audit | Security Lead | Jan 2027 |
| MR-07 | Adopt cyber-insurance renewal with ransomware cover | Legal | Dec 2026 |

## 4. Resourcing and risk-appetite confirmation

The committee confirmed the documented risk appetite (no unmitigated High/Critical
residual risk) and approved additional engineering time for Wave 1 remediation.

## 5. Conclusion

The ISMS remains suitable, adequate, and increasingly effective. With the approved
actions, the organization is positioned for the Stage 1 audit in January 2027.

*Next management review: Q1 2027 (post-Stage 1).*
