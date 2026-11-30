# Knowledge index

Reference filenames use descriptive topic names without chapter numbers. This index and the [complete reading guide](manual-guide.md) define the reading order. Choose a complete chapter to learn a workflow, or a focused card to diagnose one question; both live in the same folder.

This directory brings together concepts, procedures and focused scenarios for
people and assistants. Controls and availability can vary by deployment; verify
the applicable environment and permissions before acting. Python Agent building
and delivery follow the SDK 2.x / A2A route.

Core chapters contain the full procedure, examples, failure paths and verification
steps for their topic. Focused cards provide a quick diagnostic route and link
back to those chapters; they do not replace the detailed material.

Before hosted actions, [identify the actual environment and page](environment-and-ui.md) and use the [structured page map](ui-page-map.json).

## Meet your guide

- [Nova: identity, welcome and how to ask](nova-persona.md)

## Guided Agent development

- [First Agent, existing project and advanced design](developer-journey/native-guidance.md)
- [Select capabilities and inspect the authorized catalog](developer-journey/capability-selection.md)
- [Understand and review an Agent manifest](developer-journey/manifest-guide.md)
- [Check the intended project stage](developer-journey/project-preflight.md)
- [Review findings and preserve decisions](developer-journey/review-contract.md)
- [Plan trials and inspect actual results](developer-journey/testing-and-cases.md)

## Complete manual

Open the [complete chapter directory](manual-guide.md) for all user journeys, Studio modules, SDK and backend guides, organization administration and twenty-eight practice exercises. The [coverage inventory](manual-coverage.json) explains every source page's destination.

## Find your route

Start with the [guide for people](../USER-GUIDE.md) for an introduction, or the
[Agent entrypoint](../SKILL.md) when an assistant is performing a task. The
[knowledge map](knowledge-map.md) explains the package and the smallest useful
reading path. For a term, task or document, use the [lookup instructions](lookup-and-freshness.md).

| I want to… | Start here | Continue when needed |
|---|---|---|
| Use an actual workflow or Python example | [Bundled examples](examples.md) | Native Studio JSON, local Agent servers, caller and tool fragments |
| Build a visual Studio workflow | [First Studio workflow](studio-first-workflow.md) | [Editor and recovery](studio-editor-and-recovery.md), then [publish and deliver](studio-publish-and-deliver.md) |
| Build a Python Agent | [Setup and compatibility](setup-and-compatibility.md), then [build an Agent](build-an-agent.md) | [Interfaces and results](interfaces-and-results.md), then [deployment](deployment-workflow.md) for hosted delivery |
| Understand a term | [Glossary](glossary.md) | Follow its related reading; use [concepts](concepts.md) for the overall model |
| Check a returned file or find a saved answer | [Interfaces and results](interfaces-and-results.md) | Compare file contents, required output fields and the same saved request |
| Connect a tool or a specialist Agent | [Tools and human decisions](tools-and-approval.md) | Inspect the tool contract and follow both child and parent results |
| Hand a first task to a new user | [Training and delivery handover](learning-and-delivery-handover.md) | Supply the entry, sign-in context, sample, expected output and retrieval steps |
| Resolve a specific symptom | [Focused knowledge cards](#focused-knowledge-cards) | Read the linked procedure and prerequisites for the affected route |
| Resolve account or publication access | [Account and Publisher scenarios](#account-and-publisher-scenario-cards) | Verify the actual identity, permissions and saved result |

Studio can call an installed code Agent, but the two authoring routes do not
require one another. Select pages by the task and follow their prerequisites.
The knowledge pages are in `references/`.

## Concepts and orientation

- [Company and product basics](company-and-product.md)
- [Concepts for building and using Agents](concepts.md)
- [Terminology](glossary.md)
- [Learn from one task to a hosted result](learning-path.md)
- [Manual topics and further reading](source-map.md)

## Setup and compatibility

- [Start with a supported workstation](start-here.md)
- [Prepare the SDK, CLI and delivery environment](setup-and-compatibility.md)
- [Configure a hosted CLI environment and sign in](cli-environment-and-login.md)

## Build and deliver

- [Build your first Studio workflow](studio-first-workflow.md)
- [Use the Studio editor and protect a draft](studio-editor-and-recovery.md)
- [Prepare Studio knowledge and connections](studio-knowledge-and-connections.md)
- [Publish a Studio workflow for its audience](studio-publish-and-deliver.md)
- [Build an Agent from first input to a verified result](build-an-agent.md)
- [Choose the interface and retrieve its result](interfaces-and-results.md)
- [Publish a version and install it for its caller](deployment-workflow.md)
- [Fill installation settings, Secrets and policy](installation-configuration.md)
- [Build with models, document knowledge and memory](knowledge-and-models.md)
- [Use capabilities and handle a human decision](tools-and-approval.md)
- [Train users and prepare a delivery handover](learning-and-delivery-handover.md)

## Account and Publisher scenario cards

- [New account journey and synthetic scenario set](new-account-journey.md)
- [Account, membership and role scenarios](account-access.md)
- [Publisher and publication scenarios](publisher-access.md)
- [Release, installation and caller access scenarios](release-and-caller-access.md)
- [Onboard people and manage organization access](organization-access.md)
- [Hand over a backend Service Account](service-account-handover.md)
- [Prepare the caller and its permissions](authentication.md)

## Operations and results

- [Review spending, limits and audit history](costs-limits-and-audit.md)
- [Diagnose a run and restore service](operations-and-troubleshooting.md)
- [Compare an approved release with the installed version](release-and-version-management.md)
- [Evaluate a saved Agent answer](evaluation.md)
- [Maintain credentials, connections and installed versions](maintenance.md)
- [Check delivery and recover an incomplete request](verification-and-recovery.md)

## Focused knowledge cards

- [Recover credentials and connected operations](connection-and-credential-lifecycle.md)
- [Investigate cost, budgets and throttling](usage-budget-rate-triage.md)
- [Validate retrieval and a source-backed answer](knowledge-ingestion-and-answer-validation.md)
- [Continue a pending human decision](approval-decision-and-continuation.md)
- [Validate the first Studio workflow](studio-first-workflow-validation.md)
- [Correlate runs, logs and audit records](run-diagnostics.md)
