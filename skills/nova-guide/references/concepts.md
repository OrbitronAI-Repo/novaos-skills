# Concepts for building and using Agents

An Agent is a program that accepts input, performs a defined task and returns a
result. It can use programmed rules, a language model or tools. Use these concepts
to identify what you are building and which resources it needs.

| Concept | Meaning and consequence |
|---|---|
| Agent skill | A named operation offered by one Agent; its name is not a universal platform command |
| Instruction skill package | Guidance such as this folder; loading it does not create a hosted Agent |
| Workflow | Connected steps, built visually in Studio or composed in code |
| SDK | Programming interfaces for building or calling an Agent |
| CLI | A separate command-line tool for project and deployment operations |
| A2A | Agent2Agent, the communication protocol used by the manual's Python examples |
| Publisher | The publishing identity used for a release; its access differs from consumer access |
| Organization | The selected work and access scope |
| Manifest | The Agent package's declared identity, interfaces, configuration and dependencies |
| Release version | A particular published Agent package |
| Catalog Agent ID | Identifies the published Agent selected for installation |
| Instance ID | Identifies an installation owned by a user or Service Account |
| Run ID | Identifies one platform execution and its saved result |
| A2A Task ID | Identifies a task on the direct A2A interface |
| Service Account | The identity an application backend uses to call NovaOS |

Publication, release review, installation and execution are separate stages.
An installation can remain on a different version from the catalog. Keep each
identifier with the interface or screen that returned it.

An A2A caller sends a message and inspects its returned Task, state and artifacts.
Artifacts contain the useful output. Completion of processing can still produce
a negative business decision, such as a request being outside a policy. Check
what the result means rather than relying on the state label alone.

Studio and the Python SDK offer different authoring routes. An application may
present its own interface while its backend uses a Service Account. Choose the
route that matches the reader's task, then use the [learning path](learning-path.md).
