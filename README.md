# SmartTriage911

| Type | Status | Data | Public release |
|---|---|---|---|
| Academic project | Academic simulation | Sample values | **Excluded** pending safety review |

**Academic, rule-based simulation. It is not a clinically validated emergency response system and not a trained AI model. It does not connect to 911 or any emergency service. In an emergency, call 911.**

**Not intended for real emergency or clinical use. Excluded from public release pending a safety review.**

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
| [Executive presentation (PDF, 7 slides)](smarttriage911-executive-presentation.pdf) | Separates proposed capabilities from what was built |
| [smarttriage911_original_sanitized.ipynb](smarttriage911_original_sanitized.ipynb) | Original notebook; location output redacted, status note added |
| [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md) | What is implemented vs proposed |
| [triage_excerpts.py](triage_excerpts.py) | Lightly trimmed excerpts from the original notebook, with a request timeout added |
| [original-output-triage-graph.jpg](original-output-triage-graph.jpg) | Saved notebook output: triage flow graph |
| [original-output-location-steps.png](original-output-location-steps.png) | Saved notebook output: location lookup steps |
| [DEVELOPMENT.md](DEVELOPMENT.md) | Design, diagrams, requirement status, run notes |

## How to review or run
Read `triage_excerpts.py` alongside DEVELOPMENT.md. To run the excerpts, see "Running the excerpts" in DEVELOPMENT.md.

## Limitations and lessons learned
- Triage is keyword matching. Any symptom without a listed phrase is labeled non-urgent, which would be unsafe in real use.
- The original notebook's headings describe it as "AI-powered" and mention continuous learning and HIPAA compliance. **These are design aspirations. None is implemented or assessed.**
- Location comes from an IP address, not GPS. Resources are five hard-coded samples; the nearest one was 2,414 miles from the looked-up location.
- No app interface was built and no calls are placed.
- AI-assisted coding gets an idea running fast. Name the technique honestly: rules are not a model. Test data has to match the real world. A working back end is the start, not the finish.

## Links
- [Executive presentation (7 slides, Canva)](https://canva.link/kenlu0a4p40qdwp)
- [Original DataCamp workspace](https://www.datacamp.com/datalab/w/191a7772-7989-4244-a331-36d8b0c1e7ac) (viewable by anyone with the link)

---
Maintained by Eryka Vincent, MSHI, PMP®. Private repository: restricted-access technical evidence.
This documentation was organized with AI assistance (Claude) in December 2026 from existing project materials.

## Presentation files

[PowerPoint](presentations/smarttriage911-executive-presentation.pptx) | [PDF](presentations/smarttriage911-executive-presentation.pdf) | [Folder](presentations/)
