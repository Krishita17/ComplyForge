# Incident Response Plan

| | |
|---|---|
| **Document ID** | D-23 / POL-004 |
| **Owner** | Security Lead (CISO function) |
| **Approved by** | Security Steering Committee |
| **Version** | 2.0 |
| **Effective date** | 2026-03-10 |
| **Next review** | 2027-03-10 (and after every SEV1/SEV2) |
| **Classification** | Internal |
| **Annex A controls** | A.5.24, A.5.25, A.5.26, A.5.27, A.5.5, A.6.8 |

> Sample ISMS plan for the fictional **Sightline** platform. Synthetic content.

## 1. Purpose and scope

Define how Harborline prepares for, detects, responds to, and learns from information
security incidents affecting Sightline, its data, or its customers.

## 2. Definitions

- **Event** — an observable occurrence in a system or network.
- **Incident** — an event (or series) that compromises, or threatens to compromise, the
  confidentiality, integrity, or availability of information.

## 3. Severity classification

| Severity | Criteria | Target response |
|---|---|---|
| **SEV1 — Critical** | Confirmed breach of customer/Restricted data; major outage; ransomware | Immediate; 24/7 mobilization |
| **SEV2 — High** | Likely compromise; significant service degradation | ≤ 1 hour |
| **SEV3 — Medium** | Contained issue; limited impact | ≤ 1 business day |
| **SEV4 — Low** | Minor policy violation; no data impact | ≤ 3 business days |

## 4. Roles (incident response team)

| Role | Responsibility |
|---|---|
| **Incident Commander** (Security Lead or delegate) | Owns the response; declares severity; coordinates. |
| **Technical Lead** (Platform/SRE) | Investigation, containment, eradication, recovery. |
| **Communications Lead** (Legal/Comms) | Internal/external notifications; regulator and customer comms. |
| **DPO** | Assesses personal-data impact and notification obligations. |
| **Scribe** | Maintains the incident timeline and evidence log. |

## 5. Response lifecycle (NIST 800-61 aligned)

1. **Preparation** — runbooks, on-call rotation, MDR provider, tabletop exercises.
2. **Detection & analysis (A.5.25)** — alerts from SIEM/MDR and the reporting channel are
   triaged; severity is assigned.
3. **Containment** — short-term (isolate) and long-term (patch, rotate credentials).
4. **Eradication** — remove the root cause; validate.
5. **Recovery** — restore services; monitor for recurrence.
6. **Post-incident (A.5.27)** — blameless postmortem within 5 business days; corrective
   actions tracked in the POA&M; recurring themes feed the risk register.

## 6. Reporting a security event (A.6.8)

Anyone can report a suspected event via `#security-report` (Slack) or `security@harborline.example`.
Reports are acknowledged and triaged within the SEV response targets. **When in doubt,
report.**

## 7. Breach notification (A.5.5, A.5.31)

Where an incident involves personal data, the DPO assesses notification obligations
(e.g., **GDPR 72-hour** supervisory-authority notification; applicable US state laws;
contractual customer-notification terms). The authority-contact register is maintained
for timely reporting.

## 8. Evidence handling

The Scribe maintains a timeline and preserves relevant logs and artifacts to support
investigation and legal defensibility. *(A formal forensic chain-of-custody procedure is
a tracked remediation item — see gap A.5.28.)*

## 9. Playbooks (summaries)

| Scenario | First actions |
|---|---|
| **Account compromise** | Disable account, revoke sessions/tokens, reset credentials, review access logs, check for lateral movement. |
| **Data exposure** | Identify data and scope, contain source, preserve evidence, engage DPO for notification assessment. |
| **Ransomware/malware** | Isolate affected hosts, invoke backups/DR, engage MDR, do not pay without executive + legal decision. |

## 10. Testing and review

The plan is exercised at least twice a year (tabletop or simulation) and reviewed after
every SEV1/SEV2 and at least annually.
