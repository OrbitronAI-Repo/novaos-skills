# Navigate the knowledge package

This package helps a person or an assistant find guidance for building, using
and delivering Agents. It is a reviewed snapshot: follow the actual environment,
permissions and version-specific sources when carrying out a task.

```text
Person:    README.md ──> USER-GUIDE.md ──> references/INDEX.md ──> selected page
Assistant: SKILL.md ──> package check + Nova persona ──> task route or lookup ──> selected pages + prerequisites
                              │
                  glossary / concepts for unfamiliar terms
                              │
                 current sources + target readback for action
```

Use the [complete manual directory](manual-guide.md) when you want the whole reading sequence. Use the [coverage inventory](manual-coverage.json) to inspect which source topics were integrated, consolidated or kept as historical concepts.

## What each part is for

| Part | Purpose | Open it when… |
|---|---|---|
| [README.md](../README.md) | Package introduction and first reading choices | Opening the package for the first time |
| [SKILL.md](../SKILL.md) | Assistant entrypoint, initial checks, route selection and result verification | An assistant is asked to use this skill |
| [Nova persona](nova-persona.md) | Identity, first welcome, question examples and conversational behavior | An assistant begins a NovaOS task or a person asks to get to know Nova |
| [USER-GUIDE.md](../USER-GUIDE.md) | Human orientation and selected excerpts with links to fuller guidance | A person is new to the package |
| [Concepts](concepts.md) and [glossary](glossary.md) | Overview of the model and defined terms with distinctions and further reading | A term or relationship is unclear |
| [Knowledge index](INDEX.md) | Navigation across chapters, development references and cards | Browsing or selecting the next procedure |
| `references/` | Concepts, setup, build and delivery guidance, access scenarios and operational procedures in one knowledge folder | The selected task needs their context or steps |
| [Scenario cards](../references/INDEX.md#account-and-publisher-scenario-cards) and [focused cards](../references/INDEX.md#focused-knowledge-cards) | Bounded examples and decision paths for an access situation or symptom | The situation matches the card; read linked prerequisites too |
| [Lookup](lookup-and-freshness.md), `scripts/lookup.py` and `references/index.json` | Deterministic term, task and document discovery using packaged records | Choosing a small set of relevant documents |
| `references/access-scenarios.json` | Structured synthetic access examples, not account records or test results | Inspecting the examples behind access guidance |
| [Update the skill](../README.md#update-the-skill) and `snapshot.json` | Package refresh procedure and inventory for integrity checking | Checking or staging an update |

`references/` holds the knowledge, `scripts/` holds the local helpers, and
`assets/` holds templates copied into private project records. The workstation
checker is `scripts/preflight.py`; the project declaration checker is
`scripts/check_agent_project.py`. They check different prerequisites. Select the page that addresses the task,
follow its prerequisites and verify changing claims in the relevant current source. Lookup IDs are
opaque identifiers; open
the current `read` paths returned by lookup rather than deriving paths from IDs.

## A project from requirement to verified result

Follow [guided development](developer-journey/native-guidance.md) for a first Agent, an existing project review or advanced design. Reuse prior decisions, choose the intended stage, then load only the next needed reference. [Capability selection](developer-journey/capability-selection.md) connects models, tools, knowledge, memory, human decisions, budgets and recovery. Keep the [private project record](../assets/project-review.template.json) separate from the Agent manifest and this package's snapshot.

## Choose an authoring route

- **Visual workflow:** begin with [the first Studio workflow](../references/studio-first-workflow.md), then consult the editor, connections and publication chapters as needed. A matching issue may have a [focused card](../references/INDEX.md#focused-knowledge-cards).
- **Python Agent:** start with [setup and compatibility](setup-and-compatibility.md), then [build an Agent](build-an-agent.md). Use [interfaces and results](interfaces-and-results.md) to call it and [deployment](deployment-workflow.md) when hosted delivery is requested.
- **Both:** Studio can call an installed code Agent. Read the applicable parts of both routes and verify the actual caller and installed version.

## Minimal loading for an assistant

1. Read [SKILL.md](../SKILL.md), follow its applicable initial checks, then read [Nova's persona](nova-persona.md) before substantive guidance.
2. Identify the outcome and route. Use the entrypoint's route table or [lookup](lookup-and-freshness.md) for a term, task or document.
3. Read the relevant returned paths and their prerequisites. Add concepts or a focused card only when they help answer the question. Open broader chapters when the situation requires them.
4. Before version-sensitive or hosted action, check the matching public SDK or CLI source and the authorized target state. Inspect and reopen the actual result as directed by the relevant procedure.

Lookup returns paths and summaries, not authorization or proof of a current
feature. A no-match is a discovery limitation; simplify the query or use the
knowledge index. A passing local hash check shows consistency with the bundled
inventory, not online freshness or publisher identity. See
[lookup and freshness](lookup-and-freshness.md) and [updating](../README.md#update-the-skill).
