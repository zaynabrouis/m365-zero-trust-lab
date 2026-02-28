# Microsoft 365 Zero Trust Lab

Security lab for a Microsoft 365 E5 developer environment focused on Zero Trust architecture, identity hardening, and endpoint visibility.

## Project Goal

Build a beginner-friendly cybersecurity engineering lab that simulates real Microsoft cloud security workflows:

- Authenticate securely with Microsoft Entra ID
- Design and test Conditional Access controls
- Review endpoint telemetry with Microsoft Defender for Endpoint
- Integrate identity and security logs for investigation

## Zero Trust Scope

This lab follows core Zero Trust principles:

- **Verify explicitly**: Strong identity checks and policy-based access decisions
- **Use least privilege access**: Limit scope with role and app permissions
- **Assume breach**: Monitor logs/signals continuously and investigate suspicious behavior

## Lab Components

### 1) Microsoft Entra ID Authentication

Authentication is handled through an Entra app registration using OAuth 2.0.  
The Python example in this repo uses MSAL to request a token and call Microsoft Graph.

Recommended learning path:

1. Register an app in Entra ID
2. Add API permissions for Microsoft Graph
3. Grant admin consent (only in your lab tenant)
4. Use token-based calls for identity and security data

### 2) Conditional Access Policy Design

In a real tenant, test policies in report-only mode first:

- Require MFA for privileged roles
- Block legacy authentication protocols
- Enforce compliant device requirement for high-risk apps
- Restrict administrative access by trusted network/location

Use staged rollout and exclusions for break-glass accounts.

### 3) Defender for Endpoint Monitoring Strategy

Baseline strategy for this lab:

- Track device risk and exposure trends
- Monitor high-severity alerts and incident timelines
- Correlate endpoint alerts with user sign-ins and risky activity
- Build triage notes and response playbooks per incident type

### 4) Log Integration and Investigation

Suggested data sources:

- Entra sign-in logs
- Audit logs
- Defender incidents and alerts
- Device posture/compliance context (from Intune)

Goal: connect identity, device, and security signals into one investigation flow.

## Repo Structure

- `README.md` - lab documentation and architecture notes
- `scripts/graph_auth_example.py` - beginner example of Microsoft Graph authentication flow

## Quick Start

1. Create a Microsoft 365 E5 developer tenant
2. Register a test app in Microsoft Entra ID
3. Install dependencies:

```bash
pip install msal requests
```

Or install from:

```bash
pip install -r requirements.txt
```

4. Configure environment variables:

```bash
set AZURE_TENANT_ID=your-tenant-id
set AZURE_CLIENT_ID=your-client-id
set AZURE_CLIENT_SECRET=your-client-secret
```

5. Run the script:

```bash
python scripts/graph_auth_example.py
```

## Disclaimer

This is a student-friendly lab project for learning and testing.  
Do not use sample credentials in production. Follow your organization security policy for real environments.