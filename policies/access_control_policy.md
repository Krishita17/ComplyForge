# Access Control Policy

| | |
|---|---|
| **Document ID** | D-21 / POL-002 |
| **Owner** | Platform / DevOps Lead |
| **Approved by** | Security Lead (CISO function) |
| **Version** | 2.2 |
| **Effective date** | 2026-03-01 |
| **Next review** | 2027-03-01 |
| **Classification** | Internal |
| **Annex A controls** | A.5.15, A.5.16, A.5.17, A.5.18, A.8.2, A.8.3, A.8.5 |

> Sample ISMS policy for the fictional **Sightline** platform. Synthetic content.

## 1. Purpose and scope

Define how logical and physical access to Sightline information and systems is
granted, managed, reviewed, and revoked, on a least-privilege, need-to-know basis.
Applies to all users (employees, contractors, service accounts) and all environments.

## 2. Principles

- **Least privilege & need-to-know** — users receive only the access required for their role.
- **Deny by default** — access is explicitly granted, never assumed.
- **Segregation of duties** — conflicting duties are separated; where team size prevents
  this, compensating controls (review, logging) apply.
- **Accountability** — every action is attributable to a unique identity.

## 3. Identity management (A.5.16)

- Each user has a unique identifier; shared accounts are prohibited except approved,
  logged service accounts with named owners.
- Identity lifecycle (joiner / mover / leaver) is automated via the IdP (Okta) and HRIS.
- Access is provisioned on hire, changed on role change, and **revoked same-day** on
  termination.

## 4. Authentication (A.5.17, A.8.5)

- Single sign-on (SSO) is used for all supported systems.
- **Multi-factor authentication is mandatory** for all users. Administrators use
  phishing-resistant MFA (FIDO2/WebAuthn).
- Passwords follow the NIST 800-63-aligned standard; secrets are stored in a managed
  vault, never hard-coded.

## 5. Authorization and access rights (A.5.15, A.5.18, A.8.3)

- Access follows **role-based access control (RBAC)**; roles map to least-privilege
  permission sets.
- Application data access enforces **per-tenant isolation**; cross-tenant access is denied.
- Access requests are approved by the resource owner and recorded.

## 6. Privileged access (A.8.2)

- Privileged (administrative) access is restricted, approved, and logged.
- **Just-in-time elevation** with approval is required for production administrative
  access; standing administrative access is minimized and under active remediation.
- Privileged sessions to sensitive systems are logged.

## 7. Access review (A.5.18)

- User access is recertified **at least quarterly**; privileged and third-party access
  is prioritized.
- Reviews are evidenced; access no longer required is removed promptly.

## 8. Remote and endpoint access

- Administrative access requires company-managed, MDM-enrolled, encrypted endpoints that
  meet compliance posture (ZTNA).

## 9. Compliance

Non-compliance is handled per the Information Security Policy. Exceptions are
risk-assessed, time-bound, and approved by the Security Lead.

## 10. Review

Reviewed at least annually and on significant change.
