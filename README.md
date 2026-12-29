# SmartTriage911

**Academic, rule-based simulation. It is not a clinically validated emergency response system and not a trained AI model. It does not connect to 911 or any emergency service. In an emergency, call 911.**

## Overview and objectives
An academic concept for a mobile app that helps people find emergency help when the 911 system is disrupted, with a Python simulation of its back-end logic. Built for MAN 6581 Project Management, University of North Florida, Spring 2025, by a team of three.

Objectives: address communication gaps during outages, improve access to verified resources, reduce language and location barriers, and demonstrate project management and technology planning. It is meant to support 911, never replace it.

## Technologies actually used
Python in DataCamp DataLab, NetworkX, Matplotlib, Requests, geopy, an IP-based location lookup, Graphviz.

## My contributions, AI assistance and team attribution
| Who | Work |
|---|---|
| Me | Originated the concept; advised on technical feasibility; translated the need into business and technology objectives; identified technical risks and dependencies; built the Python simulation |
| Team (shared) | Project charter, scope, schedule, resource and budget planning, risk and stakeholder registers, final presentation |
| AI | The notebook was built with AI coding assistance. Much of the code and explanatory text was AI-generated. I directed the work, chose what to build, ran it and assembled the results |

## Technical evidence
| File | What it is |
|---|---|
| [Presentation (PDF, 11 slides)](presentations/smart-triage-911-presentation.pdf) | Separates proposed capabilities from what was built |
| [smarttriage911_original_sanitized.ipynb](smarttriage911_original_sanitized.ipynb) | Original notebook; location output redacted, status note added |
| [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md) | What is implemented vs proposed |
| [triage_excerpts.py](triage_excerpts.py) | Lightly trimmed excerpts from the original notebook |
| [original-output-triage-graph.jpg](original-output-triage-graph.jpg) | Saved notebook output: triage flow graph |
| [original-output-location-steps.png](original-output-location-steps.png) | Saved notebook output: location lookup steps |
| [DEVELOPMENT.md](DEVELOPMENT.md) | Design, diagrams, requirement status, run notes |
| [docs/architecture/](docs/architecture/) | Process maps, conceptual architecture and technical design document (see below) |

## Architecture and technical documentation
Business process maps and a technical design document for the proposed design. The **current-state workflow is an illustrative, hypothetical model** and was not validated. The Python rule simulation is shown as an academic decision-support proof of concept, not an operational emergency response system. Every item is labeled implemented or proposed, consistent with [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md).

| Item | File |
|---|---|
| Technical design document | [Technical-Design-Document.md](docs/architecture/Technical-Design-Document.md) |
| Diagram pack | [PDF](docs/architecture/Architecture-Diagrams.pdf) \| [PowerPoint](docs/architecture/Architecture-Diagrams.pptx) |
| Current-state workflow (AS-IS, illustrative) | [PNG](docs/architecture/Current-State-Workflow.png) |
| Future-state workflow (TO-BE) | [PNG](docs/architecture/Future-State-Workflow.png) |
| Current vs future state | [PNG](docs/architecture/Current-vs-Future-State.png) |
| Conceptual technical architecture | [PNG](docs/architecture/Conceptual-Technical-Architecture.png) |
| Editable Mermaid sources | [docs/architecture/](docs/architecture/) (`src-*.mmd`) |

![Conceptual technical architecture](docs/architecture/Conceptual-Technical-Architecture.png)

## How to review or run
Read `triage_excerpts.py` alongside DEVELOPMENT.md. To run the excerpts, see "Running the excerpts" in DEVELOPMENT.md.

## Limitations and lessons learned
- Triage is keyword matching. Any symptom without a listed phrase is labeled non-urgent, which would be unsafe in real use.
- The original notebook's headings describe it as "AI-powered" and mention continuous learning and HIPAA compliance. **These are design aspirations. None is implemented or assessed.**
- Location comes from an IP address, not GPS. Resources are five hard-coded samples; the nearest one was 2,414 miles from the looked-up location.
- No app interface was built and no calls are placed.
- AI-assisted coding gets an idea running fast. Name the technique honestly: rules are not a model. Test data has to match the real world. A working back end is the start, not the finish.

## Links
- [Original DataCamp workspace](https://www.datacamp.com/datalab/w/191a7772-7989-4244-a331-36d8b0c1e7ac) (viewable by anyone with the link)

---
Maintained by Eryka Vincent, MSHI, PMP®. Private repository: restricted-access technical evidence.
This documentation was organized with AI assistance (Claude) in December 2026 from existing project materials.

## Presentation files

[PowerPoint](presentations/smart-triage-911-presentation.pptx) | [PDF](presentations/smart-triage-911-presentation.pdf) | [Folder](presentations/)
