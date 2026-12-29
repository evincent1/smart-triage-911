# SmartTriage911: Technical Design Document

**Author:** Eryka Vincent, MSHI, PMP® | **Status:** Academic proof of concept with a proposed design | **Date:** December 2026

> **Read this first.** SmartTriage911 is an academic, rule-based simulation. It is not a clinically validated emergency response system, not a trained AI model, and it does not connect to 911 or any emergency service. In an emergency, call 911.

**Status vocabulary used throughout**

| Label | Meaning |
|---|---|
| Implemented | Exists in the original academic notebook (see [IMPLEMENTATION_STATUS.md](../../IMPLEMENTATION_STATUS.md)) |
| Simulated | The code only prints a message or uses sample data |
| Proposed | A design idea for discussion. Not built, not tested |
| Illustrative | A hypothetical model, not independently validated |

## 1. Purpose and scope

**Purpose.** Document how the SmartTriage911 concept could be structured, using the academic notebook as a decision-support proof of concept, and show business process mapping and technical documentation skills.

**In scope.** The baseline process for seeking help when 911 is disrupted (illustrative), the proposed digital process, the conceptual architecture, and what the notebook actually does.

**Out of scope.** Any live emergency use, clinical validation, integration with 911 or dispatch systems, production source code, and real personal or health data.

## 2. Business and technical requirements

Requirement IDs come from [DEVELOPMENT.md](../../DEVELOPMENT.md).

| ID | Requirement | Status in the notebook |
|---|---|---|
| FR-01 | Emergency assistance landing page | Partial: text menu only |
| FR-02 | Access to official emergency contacts | Simulated: prints a message |
| FR-03 | Guided incident intake | Partial: one free-text prompt |
| FR-04 | Incident category selection | Not built |
| FR-05 | Manual location entry | Not built |
| FR-06 | GPS location | Partial: approximate IP lookup |
| FR-07 | Resource directory | Partial: five sample resources |
| FR-08 | Alternative communication workflow | Simulated |
| FR-09 to FR-11 | Alerts, multilingual support, offline | Not built |

**Proposed non-functional requirements (none verified):** supports 911 and never replaces it; never delays a 911 call; never lowers urgency; accessible and multilingual; consent for location; full audit trail; human review of critical and unmatched cases.

## 3. Current-state assessment

![Current-state workflow](Current-State-Workflow.png)

*Editable source: [src-Current-State-Workflow.mmd](src-Current-State-Workflow.mmd)*

**This is an illustrative, hypothetical model.** It was not validated with 911 operators, residents or data, and it makes no claim about real response times or volumes.

| Element | Illustrative baseline |
|---|---|
| Actors | Person needing help; family, bystanders and other channels; 911 call center; responders |
| Initiation | An emergency occurs and the person calls 911 |
| Manual activities | Voice questions, verbal location, manual search for numbers or facilities |
| Information exchanges | Spoken, unstructured, may be repeated between people |
| Decision points | Is the 911 line available? Was help reached? Dispatcher judgment |
| Handoffs | Person to dispatcher; dispatcher to responders; person to other channels |

**Potential inefficiencies and risks (hypothetical):** R1 unstructured verbal exchange can miss or repeat details; R2 manual search can return unverified or incomplete information; R3 verbal location and language barriers; R4 delay and extra effort when the line is unavailable.

## 4. Future-state design

![Future-state workflow](Future-State-Workflow.png)

*Editable source: [src-Future-State-Workflow.mmd](src-Future-State-Workflow.mmd)*

![Current versus future state](Current-vs-Future-State.png)

| Capability | Future-state design | Status |
|---|---|---|
| Digital intake | Text menu, then guided questions | Menu implemented; guided questions proposed |
| Structured data collection | Defined symptom and location fields | Proposed (notebook has one free-text prompt) |
| Input validation | Validate and re-prompt before triage | Proposed |
| Automated workflow | Menu-driven triage, nearest facility, call routing | Implemented as a simulation; call routing only prints messages |
| Decision support | Keyword rules with three severity labels | Implemented as keyword rules. Not a model, and unsafe for real use |
| Human-in-the-loop review | Qualified review of critical and unmatched input | Proposed |
| Exception handling | Fallback to manual entry and a call-911 prompt | Proposed |
| Reporting and auditability | Audit log and reporting | Proposed |

**Proposed design rule.** Input the rules do not recognize must go to human review and never default to non-urgent. The notebook currently labels any unmatched symptom as non-urgent, which is unsafe for real use.

## 5. Component responsibilities

![Conceptual technical architecture](Conceptual-Technical-Architecture.png)

*Editable source: [src-Conceptual-Technical-Architecture.mmd](src-Conceptual-Technical-Architecture.mmd)*

| Layer | Built in the notebook | Proposed |
|---|---|---|
| User experience and frontend | Text menu, options 1 to 4 | Mobile app or responsive web |
| Identity and access management | None | Consent for location, access control |
| Application and business logic | Python keyword-rule triage and menu logic | Decision-support rules with human review |
| API and integration | IP location lookup through a third-party API | API gateway and services (FastAPI proposed) |
| Backend and data services | Five hard-coded sample resources in memory | Verified resource directory database (PostgreSQL proposed) |
| Cloud infrastructure | DataCamp DataLab notebook runtime | Cloud hosting (Microsoft Azure proposed) |
| Analytics and AI | Triage flow graph drawn with NetworkX | Reporting (Power BI proposed); AI only organizes intake |
| Monitoring and human oversight | None | Human review, audit logging, monitoring, expert review before any real use |

## 6. Conceptual data flows

1. User enters free-text symptoms in the menu (implemented).
2. Rules match keywords and return a severity label (implemented).
3. The IP address is sent to a third-party lookup, which returns approximate coordinates (implemented; sends the IP to a third party).
4. The nearest of five sample resources is computed by distance (implemented).
5. Proposed additions: structured intake fields, validation, review of flagged cases, and an audit log of inputs, outputs and reviews.

No real personal or health data is stored by the notebook. Any future version would use synthetic data for testing.

## 7. Integration requirements

| Integration | Status | Note |
|---|---|---|
| IP location lookup (ipinfo.io) | Implemented | Approximate only; the lookup returned the hosted server's location, which is redacted in this repository |
| Distance calculation (geopy) | Implemented | Used against five samples |
| Emergency call routing | Simulated | Prints messages only; no call is placed |
| Verified resource data source | Proposed | Needs an authoritative local source |
| 911 or dispatch systems | Not in scope | No connection exists or is planned in this repository |

## 8. Assumptions and dependencies

- The baseline workflow is an assumption for discussion, not a finding.
- A real version would depend on authoritative local resource data, clinical and public safety expert input, legal and privacy review, and accessibility testing.
- The notebook depends on Python, NetworkX, Matplotlib, Requests, geopy and Graphviz; versions were not recorded in the original work.

## 9. Security and privacy considerations

- No credentials, real client data or internal identifiers are in this repository. The saved location output was redacted.
- The IP-based lookup shares an IP address with a third party. Do not run it without consent.
- The notebook's headings mention HIPAA compliance and continuous learning. **These are aspirations. Nothing is implemented or assessed.**
- Proposed controls for any future version: consent for location, role-based access, encryption in transit and at rest, minimal data retention, audit logging, and privacy and security review before any use with real data.

## 10. Exception handling

| Exception | Current notebook | Proposed handling |
|---|---|---|
| Unrecognized symptom text | Labeled non-urgent (unsafe) | Route to human review; show call-911 guidance |
| Location lookup fails | May raise an error | Fall back to manual entry and a call-911 prompt |
| No nearby verified resource | Returns the nearest sample, even 2,414 miles away | Say no verified resource is nearby; show 911 guidance |
| Invalid input | Not validated | Re-prompt the user |
| Service unavailable | Not handled | Offline guidance and call-911 prompt |

## 11. Testing and validation

| Area | Done | Proposed |
|---|---|---|
| Notebook execution | Original output saved (triage graph, location steps) | Re-run with pinned versions |
| Triage rules | Not tested systematically | A test for every rule path, including unmatched input |
| Location and resources | One run showed the nearest sample 2,414 miles away | Test data that matches the real service area |
| Safety review | Not performed | Clinical and public safety expert review before any real use |
| Usability and accessibility | Not performed | Test with representative users, with consent |

No validation results are claimed beyond the saved notebook outputs.

## 12. Implementation status and future enhancements

See [IMPLEMENTATION_STATUS.md](../../IMPLEMENTATION_STATUS.md) for the authoritative list. In short: keyword triage, IP location, nearest facility from five samples and a text menu are implemented; AI triage, real calling, live tracking, multilingual and accessibility features, HIPAA compliance and mobile screens are proposed and not built.

**Proposed enhancements, in order:** structured intake with categories; validation and re-prompting; automated tests for every triage path; verified local resource data; human review and audit logging; expert review; only then any pilot with synthetic data.

## Diagram sources and attribution

Editable Mermaid sources sit beside the diagrams in this folder (`src-*.mmd`) and render in GitHub or the Mermaid Live Editor. The diagrams and this document were organized with AI assistance (Claude) in December 2026 from the existing project materials. Project attribution is unchanged: see the README.
