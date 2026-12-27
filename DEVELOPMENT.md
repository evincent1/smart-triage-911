# Technical development

## Built: notebook simulation flow
```mermaid
flowchart TD
  M[Menu loop, options 1-4] --> T[1 Triage: free-text symptoms]
  M --> F[2 Nearest facility: sample distance list]
  M --> R[3 Call routing: printed messages only]
  M --> X[4 Exit]
  T --> K{Keyword rules}
  K -->|chest pain, unconscious| C[Critical]
  K -->|fever, dizziness| U[Urgent]
  K -->|anything else| N[Non-urgent]
```

## Proposed: future architecture (nothing below was built)
```mermaid
flowchart TD
  P[Mobile app, React Native / responsive web] --> A[Python FastAPI services and API gateway]
  A --> S[Guided intake, location, communication, resource directory]
  S --> D[Microsoft Azure, PostgreSQL, monitoring, Power BI]
```
Cross-cutting: security, privacy, accessibility, AI oversight, audit logging. This design is a proposal for discussion.

## Requirement status
| ID | Requirement | In the prototype |
|---|---|---|
| FR-01 | Emergency assistance landing page | Partial: text menu only |
| FR-02 | Access to official emergency contacts | Simulated: prints a message |
| FR-03 | Guided incident intake | Partial: one free-text prompt |
| FR-04 | Incident category selection | Not built |
| FR-05 | Manual location entry | Not built |
| FR-06 | GPS location | Partial: approximate IP lookup |
| FR-07 | Resource directory | Partial: five sample resources |
| FR-08 | Alternative communication workflow | Simulated |
| FR-09 to FR-11 | Alerts, multilingual, offline | Not built |

## Running the excerpts
These are excerpts. The full notebook is [smarttriage911_original_sanitized.ipynb](smarttriage911_original_sanitized.ipynb). Menu code is not included, and only two of the five sample resources are shown.

1. `pip install -r requirements.txt` (versions were not recorded in the original work, so none are pinned)
2. In a notebook, run the cell definitions, then call `triage_assessment()`.
3. `get_user_location()` sends your IP address to a third-party service (ipinfo.io). Do not run it if you do not want that.

## Responsible-AI guardrails for any future version (proposed)
AI never delays or replaces a call to 911, never diagnoses or lowers urgency, and qualified people review what it organizes. Consent is required for location, and testing uses synthetic data.
