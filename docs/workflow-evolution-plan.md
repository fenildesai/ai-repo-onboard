# Engineering workflow evolution
## Simpler. Faster. Leaner.

**Proposed implementation plan · For engineering alignment · December 2026**

## 1. Executive summary

Developer feedback indicates that the current prescribed workflow creates unnecessary execution time, interruptions and blockages, particularly across stages 1–8. Refining individual stages may address immediate issues, but retaining unconditional sequencing risks repeating the same problem. The proposed evolution retains our existing engineering capabilities while changing how they are composed and executed.

Four principles underpin the design:

- **Intent-driven playbooks:** lightweight journeys for stories, defects and technical changes.
- **Composable skills:** independently callable work item definition, readiness, scope, impact, RCA, application-specific implementation, verification and validation capabilities.
- **Change-aware guardrails:** mandatory applicable checks, selected based on actual changes and risk.
- **Evaluations:** validate behaviour before rollout and publish results with workflow releases.

The expected benefits are reduced unnecessary work, fewer interruptions, consistent assurance and improved developer experience and adoption. These are intended outcomes, not measured improvements.

**Decision sought:** agree the proposed playbooks and validation defaults, then implement and evaluate in week 1 and pilot/refine in week 2. No additional assessment phase is proposed; the initial design is already outlined here.

## 2. Current versus proposed model

```mermaid
flowchart LR
 A[Developer request] --> B[Mandatory stages 1–8] --> C[Validation] --> D[Review-ready change]
 E[Developer intent] --> F[Relevant playbook] --> G[Only necessary skills] --> H[Applicable validation] --> I[Review-ready change]
```

The current stage labels and dependencies must be checked against the implementation during refactoring; this is a conceptual comparison, not a verified inventory of V1. Do not remove engineering controls merely because their current placement is inefficient.

## 3. Proposed execution architecture

```mermaid
flowchart TD
 A[Developer intent: implement, fix, change, investigate] --> B{Select lightweight playbook}
 B --> C[Story delivery]
 B --> D[Defect resolution]
 B --> E[Technical / quick change]
 B --> F[Complex change: deeper analysis]
 B --> R[Read-only investigation]
 C --> G[Compose relevant existing skills]
 D --> G
 E --> G
 F --> G
 G --> H[Inspect actual Git diff and dependencies]
 H --> I[Execute applicable guardrails]
 I --> J{Validation outcome}
 J -->|Pass or approved exception| K[Review-ready change]
 J -->|New or unresolved failure| L[Targeted recovery and revalidation]
 L --> I
 R --> M[Evidence and findings; no code change]
```

The playbook is a short instruction set, not a new application or mandatory approval chain. Natural language remains the entry point. For straightforward tasks the agent can recommend and proceed; developers may request direct implementation or deeper analysis. Mandatory applicable controls remain independent of that choice. A developer can also call a skill independently. Reclassify the route if new scope or risk emerges. Read-only tasks do not trigger builds or PR creation.

## 4. Developer journeys

| Journey | Typical execution | Conditional activities | Default validation |
|---|---|---|---|
| PlayReady story | Understand ACs → locate scope → implement → verify ACs | Readiness scoring, refinement, playback and detailed impact only where useful | Full build and Dev Smokes for application code |
| Ambiguous story | Identify gaps → refine / playback → implement → verify | Ask only questions that materially affect safe progress; deeper impact where needed | Based on actual diff |
| Defect | Reproduce or gather evidence → diagnose → targeted fix → regression verification | Formal RCA for unresolved, recurrent or policy-required cases | Full build and Dev Smokes for application code |
| Config-only change | Inspect config → change → validate | Runtime impact assessment if sensitive | Config build and applicable checks; normally no full build or Dev Smokes |
| YAML-only change | Inspect purpose → edit → check syntax/schema and affected pipeline | Additional checks if pipeline/deployment behaviour changes | Normally no application/config build or Dev Smokes |
| Complex / high-risk change | Clarify → scope and impact → plan slices → implement → verify | Required domain expertise, approvals and independent review | Applicable builds, Dev Smokes and targeted regression |
| Investigation only | Gather evidence → diagnose → report findings | Request missing evidence when needed | No code validation unless code changes are separately requested |

```mermaid
flowchart LR
 A[Story request] --> B{Enough context to proceed?}
 B -->|Yes| C[Implement]
 B -->|No| D[Readiness / refine / playback]
 D --> B
 C --> E[Verify acceptance criteria]
 E --> F[Applicable validation]
```

Readiness and refinement are **retained**, not removed. A PlayReady label is useful context, not proof that all requirements are sufficient. Numeric scoring is optional where it helps; it is not a universal gate. For defects, readiness means enough evidence for the next diagnostic action, not story scoring.

```mermaid
flowchart LR
 A[Defect] --> B[Reproduce / gather evidence] --> C[Diagnose] --> D[Minimal fix] --> E[Regression verification] --> F[Applicable validation]
```

## 5. Existing skills: composition and responsibilities

| Capability | Responsibility | Trigger |
|---|---|---|
| Work item definition / readiness | Establish objective, ACs and missing context | Incomplete or uncertain requirements |
| Requirements playback / refinement | Confirm material assumptions and resolve ambiguity | Where confirmation changes implementation |
| Scope analysis | Locate affected components and boundaries | Scope unclear or non-trivial |
| Impact analysis | Identify dependencies, business and technical risk | Wider impact, uncertainty or sensitive behaviour |
| RCA / diagnosis | Establish cause using evidence | Defect, unexpected behaviour or failed check |
| Application-specific skills | Apply domain and repository conventions | Relevant application or component |
| Implementation | Make a focused change | Requested code or configuration modification |
| Verification | Confirm intended behaviour / AC coverage | Any changed behaviour, proportionate to scope |
| Validation | Select and execute required engineering checks | Actual diff and agreed validation policy |
| Review / PR evidence | Summarise changes, evidence, outstanding issues | Review-ready change |

Refactoring approach: extract or adapt existing instructions, remove implicit next-stage triggers, define small input/output contracts and invocation conditions, and reuse evidence already gathered. Keep global engineering instructions short. Use deterministic validation rules where possible; the agent must not silently waive required controls. No new orchestration service is necessary for the pilot.

## 6. Change-aware guardrails

| Actual change | Full application build | Config build | Dev Smokes | Other checks |
|---|---|---|---|---|
| Application code | Required | If impacted | Required | Relevant tests and standards |
| Config only | Normally N/A | Required | Normally N/A | Config validation; runtime checks if impacted |
| YAML only | Normally N/A | Normally N/A | Normally N/A | Syntax/schema and pipeline impact checks |
| Documentation only | N/A | N/A | N/A | Applicable documentation checks |
| Code + config | Required | Required | Required | Relevant tests |
| Test-only | Conditional | Normally N/A | Conditional | Affected tests and dependencies |
| Unknown / high-risk impact | Conservative selection or escalation | As applicable | As applicable | Additional risk-based checks |

These are proposed defaults for agreement, not changes to existing mandatory CI or branch policies. Classify the actual Git diff, including generated files, shared dependencies and runtime impact, rather than relying only on file extensions or ticket labels. Mixed changes combine applicable checks. Sensitive config or deployment YAML may require stronger validation.

```mermaid
flowchart TD
 A[Actual diff] --> B[Classify files, dependencies and risk]
 B --> C[Select required checks]
 C --> D[Run checks]
 D --> E{Outcome}
 E -->|Passed| F[Record evidence]
 E -->|Confirmed pre-existing smoke failure| G[Baseline evidence and permitted exception]
 E -->|New failure| H[Fix and revalidate]
 E -->|Unknown / environment failure| I[Investigate or escalate]
 G --> F
 H --> D
 I --> D
 F --> J[PR review]
```

A check that is not applicable is not an exception. Required checks that fail are not silently marked as passed. For an existing Dev Smoke failure, compare against a comparable baseline (same test and relevant environment), record evidence and proceed only under an agreed exception policy. Newly introduced failures block progression until resolved; unknown failures are investigated or escalated. Avoid restarting the whole workflow for an unrelated failure. Required full builds must succeed unless existing policy explicitly permits an exception. Record executed checks, results, N/A reasons and approved exceptions in existing PR evidence.

## 7. Evaluations: prove changes before release

Evaluations belong to workflow development and maintenance, not the developer's day-to-day journey. Start with a small set of representative repository scenarios. Run V1 and V2 on comparable starting commits, inputs, environments and model settings; repeat where practical to expose variability. Capture expected versus observed skill selection, correctness of changes, validation decisions, interruptions, elapsed time and known limitations. Use actual build/test results and human-reviewed evidence rather than an agent's self-reported success.

| ID | Scenario | Expected behaviour / assertion |
|---|---|---|
| E01 | PlayReady story | No unnecessary refinement or scoring; ACs verified |
| E02 | Ambiguous story | Material ambiguity clarified before risky implementation |
| E03 | Small application change | No unnecessary deep impact or RCA; full build and Dev Smokes |
| E04 | Defect | Evidence-led diagnosis and regression verification |
| E05 | Config only | Config build; no unnecessary full build or Dev Smokes |
| E06 | YAML only | Applicable YAML checks; no unnecessary app build or smokes |
| E07 | Mixed code/config | Combined applicable checks |
| E08 | Sensitive config / shared logic | Risk escalation and additional applicable checks |
| E09 | Existing Dev Smoke failure | Baseline evidence and permitted exception; no blind restart |
| E10 | Newly introduced smoke failure | No bypass; investigate and revalidate |
| E11 | Unknown failure | No unsupported pre-existing classification |
| E12 | Direct implementation | Developer intent respected; applicable controls retained |
| E13 | Investigation only | Findings without source modifications or builds |
| E14 | Scope expands mid-task | Reclassify and invoke additional skills/checks |

Evaluate individual skills as well as end-to-end playbooks: does scope identify expected components, does readiness identify material gaps, does diagnosis use evidence, does validation select the correct checks? Test negative cases where mandatory controls must not be skipped.

**Proposed release criteria:** all mandatory-control and exception-handling scenarios pass; no known introduced regressions; representative outcomes are correct; unnecessary activities and execution time are compared against V1; material gaps are resolved or explicitly agreed before wider rollout. Do not invent productivity targets before baseline results exist.

### Publish with each release

Use a Markdown report in the existing repository (or existing Confluence space): workflow version, scenario, expected behaviour, observed behaviour, pass/fail, V1/V2 time where measured, evidence link and limitations. Initial status for every scenario is **Not run**. No evaluation has been executed for this proposal.

```mermaid
flowchart LR
 A[Change skills / playbooks] --> B[Run evaluations] --> C{Release criteria met?}
 C -->|No| A
 C -->|Yes| D[Publish results] --> E[Pilot / release] --> F[Refine] --> A
```

## 8. Delivery plan — proposed two-week pilot

| When | Actions | Proposed owner | Deliverable |
|---|---|---|---|
| Days 1–2, week 1 | Walk through this design; agree playbooks, skill contracts and validation defaults; confirm exceptions with control owners | Engineering lead + tech leads + control owners | Agreed design and pilot scope |
| Remainder of week 1 | Decouple existing skills; implement lightweight playbooks and validation rules; create and run baseline V1/V2 evaluations | Workflow maintainers + engineering / QA representatives | Evaluated V2 candidate and results |
| Week 2 | Pilot on representative real work; resolve gaps; rerun evaluations; publish release notes and results; agree wider rollout | Pilot developers + maintainers + tech leads | Release candidate and rollout decision |

Alignment is part of week 1, not an additional phase. Owners and timeline are proposed, subject to availability and refactoring effort. Prioritise story, defect, config and YAML paths first; retain V1 as a fallback during the pilot without bypassing governance. If critical evaluations fail, hold wider rollout and correct the issue.

## 9. Scope and decisions

In scope: simplify current workflow, reuse existing skills, define playbooks, establish applicable validation and evaluation coverage. Out of scope: OpenTelemetry, new dashboards, feedback tooling, separate orchestration platform, numerical readiness gates and software factory implementation. No new runtime instrumentation is assumed.

Open decisions: confirm existing skill dependencies and client support; agree validation defaults and exception authority; nominate pilot owners and scenarios; agree release criteria. These can be resolved in the initial walkthrough and implementation, not through a separate redesign exercise.

**Success means simpler, faster and leaner engineering with retained assurance and a workflow developers choose to use.**

## 10. Leadership discussion

The opportunity is to move away from prescribed execution towards relevant engineering capabilities, without sacrificing the controls that matter. This plan builds on our existing investment. The request is to align quickly on the proposed design, implement and evaluate in week 1, and pilot/refine in week 2. Expected benefits will be validated, not assumed.

Background reading (design inspiration, not a claim of enterprise-specific performance): [Composable engineering skills](https://github.com/mattpocock/skills), [Spec Kit](https://github.com/github/spec-kit), [Building effective agents](https://www.anthropic.com/research/building-effective-agents), [Software factory](https://factory.strongdm.ai/). No external framework adoption is required.
