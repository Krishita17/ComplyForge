# Information Security Policy

| | |
|---|---|
| **Document ID** | D-02 / POL-001 |
| **Owner** | Security Lead (CISO function) |
| **Approved by** | Security Steering Committee / CEO |
| **Version** | 3.1 |
| **Effective date** | 2026-02-15 |
| **Next review** | 2027-02-15 (at least annually) |
| **Classification** | Internal |

> Sample ISMS policy for the fictional **Sightline** platform (Harborline Technologies,
> Inc.). Illustrates the apex policy ISO/IEC 27001:2022 Clause 5.2 requires. Synthetic
> content; framework references are real.

## 1. Purpose

This policy establishes Harborline Technologies' commitment to protecting the
confidentiality, integrity, and availability of information entrusted to the Sightline
platform, and sets the direction for the Information Security Management System (ISMS).

## 2. Scope

This policy applies to all Sightline information assets, the AWS production environment,
corporate systems and endpoints, and **all employees, contractors, and third parties**
that access Harborline information. It covers the ISMS scope defined in the Statement of
Applicability.

## 3. Policy statements

1. **Risk-based management.** Information security risks are identified, assessed, and
   treated through a documented risk-management process (see the Risk Management Policy
   and risk register). Risk acceptance decisions are made by the risk owner and recorded.
2. **Least privilege & access control.** Access to information is granted on a
   need-to-know, least-privilege basis and is reviewed periodically (see the Access
   Control Policy).
3. **Data protection.** Personal and customer data are classified, handled, and retained
   per the Data Classification Standard and privacy obligations (GDPR, CCPA/CPRA).
4. **Secure by design.** Security requirements are built into the software development
   life cycle, cloud architecture, and change management.
5. **Resilience.** The service maintains tested backups and business-continuity / disaster-
   recovery capability aligned to defined RTO/RPO objectives.
6. **Incident response.** Security events are reported, triaged, and responded to under
   the Incident Response Plan; lessons learned feed continual improvement.
7. **Supplier assurance.** Third parties handling Harborline data are assessed and bound
   by contractual security requirements.
8. **Awareness.** All personnel receive security awareness training and understand their
   responsibilities.
9. **Legal & regulatory compliance.** The organization identifies and meets applicable
   legal, regulatory, and contractual security requirements.
10. **Continual improvement.** The ISMS is monitored, measured, audited, and improved
    through management review.

## 4. Information security objectives

Objectives are set and measured annually (Clause 6.2 / 9.1). Current objectives:

| Objective | Target |
|---|---|
| Maintain multi-factor authentication coverage | 100% of workforce |
| Remediate critical vulnerabilities within SLA | ≥ 95% within 7 days |
| Complete security awareness training | ≥ 95% of staff |
| Validate backups by restore test | Monthly |
| Close internal-audit nonconformities | Within agreed dates |

Progress is reported in the [security metrics report](../reports/security_metrics_report.md).

## 5. Roles and responsibilities

| Role | Responsibility |
|---|---|
| Security Steering Committee | Approves policy; provides resources; accepts residual risk. |
| Security Lead (CISO fn) | Owns and operates the ISMS; maintains this policy. |
| Data Protection Officer | Privacy compliance and data-subject rights. |
| Platform / DevOps, SRE, Engineering leads | Implement and operate technical controls. |
| People Operations | Screening, onboarding/offboarding, training. |
| All personnel | Follow policy; report security events promptly. |

## 6. Compliance and exceptions

Compliance with this policy is mandatory. Violations may result in disciplinary action
(see the disciplinary process). Exceptions must be risk-assessed, time-bound, approved by
the Security Lead, and recorded in the exceptions register.

## 7. Related documents

Access Control Policy · Risk Management Policy · Incident Response Plan · Data
Classification Standard · Statement of Applicability · Secure SDLC Standard ·
Business Continuity / DR Plan.

## 8. Review

This policy is reviewed at least annually and upon significant change to the business,
technology, threat landscape, or regulatory environment.

---
*Document control: superseded versions are retained per the records-retention schedule.*
