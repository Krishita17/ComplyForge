# Security Metrics Report — 2026

| | |
|---|---|
| **Document ID** | D-10 / MET-2026 |
| **Owner** | Security Lead |
| **Period** | Jan–Nov 2026 |
| **ISO 27001 clause** | 9.1 (Monitoring, measurement, analysis and evaluation) |

> Sample measurement report for the fictional **Sightline** ISMS. Synthetic monthly data.
> Demonstrates ISO 27001 Clause 9.1 — measuring progress against security objectives.

## Objective trends

![Security objective trends](../figures/08_security_metrics.png)

## Scorecard (as of Nov 2026)

| Objective (Clause 6.2) | Target | Current | Status | Trend |
|---|---|---|---|---|
| Weighted ISMS compliance | ≥ 85% (cert readiness) | 78.7% | 🟡 Approaching | ↑ |
| MFA coverage (workforce) | 100% | 100% | ✅ Met | → |
| Awareness training completion | ≥ 95% | 96% | ✅ Met | → |
| Critical-vuln remediation within SLA | ≥ 95% in 7 days | 65% | 🔴 Below target | ↑ |
| Backup restore test | Monthly, passing | Monthly | ✅ Met | → |
| Open Critical/High control gaps | 0 before Stage 1 | 8 | 🟡 In remediation | ↓ |

## Analysis

- **Trajectory is positive.** Every tracked metric improved through 2026 as the ISMS
  matured. MFA coverage and training completion have reached target and are being held.
- **Vulnerability-remediation SLA is the key laggard.** At 65% against a 95% target, this
  is the metric most likely to surface as an audit finding (control A.8.8). The Wave 1
  remediation (single aged backlog, KEV-first prioritization) targets this directly.
- **Compliance score** rose from 52% to 78.7%; closing the Critical/High gaps is expected
  to lift it above the 85% readiness threshold before the Stage 1 audit.

## Measurement method

Metrics are collected monthly from automated tooling (control-monitoring platform,
vulnerability scanners, MDM, backup system) and the control assessment. Each objective has
a defined owner, data source, and target. Results are reviewed at the
[management review](../audit/management_review.md) and inform the risk register and POA&M.

## Actions

1. Drive vuln-SLA adherence to ≥ 95% (owner: Platform Lead; due Nov–Dec 2026).
2. Lift weighted compliance above 85% by closing Wave 1 gaps (owner: Security Lead).
3. Finalize the formal measurement plan for all objectives (owner: Security Lead; Jan 2027).
