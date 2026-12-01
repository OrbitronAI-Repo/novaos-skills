# Complete NovaOS user manual

Start with no assumed product knowledge. Read one chapter at a time, or follow a task route. The deployment workstation procedures in this package support macOS only. The Python baseline is SDK 2.x / A2A; platform features and permissions must be checked in the intended environment.

## How this manual is organized

A chapter contains the full reusable procedure: purpose, prerequisites, actions, outputs, failure handling and verification. A focused card routes a specific symptom to that chapter. Definitions live in the glossary. All chapters, cards and examples are in one `references/` folder; scripts contain only local helpers.

The reading routes below link to chapters available in this edition.

Start any hosted journey with [environment and interface recognition](environment-and-ui.md), then select the chapter below.

## Reading order and file names

File names identify topics, not chapter sequence. Begin with product and environment orientation, choose a user journey, then read only the Studio, SDK or administration chapters that journey requires. Use the focused cards for a specific symptom and return to their linked chapter for prerequisites.

## Choose the first reading

- New user: company and product, concepts, then the matching user journey.
- New builder: choose the Studio chapter for a visual workflow. For Python development or publication from a workstation, complete the environment preflight, SDK setup and the CLI steps required by that task.
- Administrator: organization onboarding, membership, SSO, roles and resources.
- Backend owner: application integration and the complete Service Account journey.
- Troubleshooter: inspect the original run and caller, then the matching focused card.
- Assistant: read `SKILL.md`, use keyword lookup, and open only the returned relevant chapters.

## Start from zero

- [Company, product, SDK, CLI and skill](company-and-product.md)
- [Identify the user's environment and current UI](environment-and-ui.md)
- [Core concepts](concepts.md)
- [First macOS environment check](start-here.md)
- [SDK and CLI setup](setup-and-compatibility.md)
- [Hosted CLI environment and first sign-in](cli-environment-and-login.md)
- [Historical concepts and compatibility](historical-compatibility.md)

## User journeys

- [First access](journey-first-access.md)
- [Deliver and use an Agent](journey-deliver-and-use.md)
- [External research team](journey-external-research.md)
- [Ask a known document](journey-known-document.md)
- [Review before an action](journey-review-before-action.md)
- [Trace and reopen a result](journey-reopen-result.md)

## Studio

- [Create the first workflow](studio-first-workflow.md)
- [Editor, snapshots and recovery](studio-editor-and-recovery.md)
- [All documented module families](studio-modules.md)
- [Models, documents and connections](studio-knowledge-and-connections.md)
- [Microsoft identity and resource scope](microsoft-connection.md)
- [Publish and deliver Chat or API](studio-publish-and-deliver.md)
- [Troubleshooting](studio-troubleshooting.md)
- [Bundled Python examples](examples.md)
- [Workflow verification](studio-first-workflow-validation.md)

## SDK and delivery

- [Learning sequence](learning-path.md)
- [Guided developer journey](developer-journey/native-guidance.md)
- [Select capabilities and inspect the live catalog](developer-journey/capability-selection.md)
- [Manifest fields and project checks](developer-journey/manifest-guide.md)
- [Complete Python build chapter](build-an-agent.md)
- [Interfaces, tasks and returned files](interfaces-and-results.md)
- [Models, Knowledge and Memory](knowledge-and-models.md)
- [Tools and human decisions](tools-and-approval.md)
- [Resume after a decision](approval-decision-and-continuation.md)
- [Routing, parallel specialists and A2A teams](agent-collaboration.md)
- [Package, publish, review and install](deployment-workflow.md)
- [Configuration, Secrets and policy](installation-configuration.md)
- [Creative Agent configuration](creative-configuration.md)
- [Saved-answer evaluation](evaluation.md)



## Architecture, integration and practice

- [Components and execution paths](architecture-overview.md)
- [Application integration and end-user flow](application-integration.md)
- [Twenty-eight guided exercises](practice-journeys.md)
- [Verify and recover safely](verification-and-recovery.md)

## Focused cards and terminology

- [Retrieval validation](knowledge-ingestion-and-answer-validation.md)
- [Authentication reference](authentication.md)
- [Maintenance](maintenance.md)
- [Terminology](glossary.md)
- [Find and refresh knowledge](lookup-and-freshness.md)

## Public reading paths

Select a topic below to open a chapter included in this public package.

The source manual contains three reviewed teaching illustrations. Images are not bundled in this instruction package; use the current authorized manual where an illustration is needed.

- [Welcome to NovaOS](company-and-product.md)
- [User Journeys — From Task to Result](user-journeys.md)
  - [01 Get access and use your application](journey-first-access.md)
  - [02 Deliver and use an Agent](journey-deliver-and-use.md)
  - [03 Research with external Agents](journey-external-research.md)
  - [04 Answer from a known document](journey-known-document.md)
  - [05 Review before an action proceeds](journey-review-before-action.md)
  - [06 Keep work usable and traceable](journey-reopen-result.md)
- [Studio](#studio)
  - [01 Quick Start — Build Your First Workflow](studio-first-workflow.md)
  - [02 Editor Basics](studio-editor-and-recovery.md)
  - [03 Modules](studio-modules.md)
  - [04 Knowledge and Connections](studio-knowledge-and-connections.md)
    - [Microsoft MCP — Architecture, User Authorization and Onboarding](microsoft-connection.md)
  - [05 Publish a Workflow](studio-publish-and-deliver.md)
  - [06 Troubleshooting](studio-troubleshooting.md)
- [SDK](#sdk-and-delivery)
  - [01 Install SDK and CLI](setup-and-compatibility.md)
  - [02 Create an Agent with the CLI](build-an-agent.md)
  - [03 Build and Call an Agent](build-an-agent.md)
    - [Agent Interfaces and Identifiers](interfaces-and-results.md)
    - [Local Quick Start Without the CLI](examples.md)
  - [04 Models, Knowledge and Memory](knowledge-and-models.md)
  - [05 Tools and Other Agents](tools-and-approval.md)
  - [06 Tasks and Human Input](interfaces-and-results.md)
  - [07 Publish and Run](deployment-workflow.md)
    - [Agent Installation Configuration — Fields, Models and Secrets](installation-configuration.md)
    - [Evaluate saved Agent outputs](evaluation.md)
  - [09 Multi-Agent Library Requests](agent-collaboration.md)
  - [11 External Agent Collaboration](agent-collaboration.md)
  - [Build a Hosted Agent — Concepts and Learning Path](learning-path.md)
    - [Case 1 — Check a Borrowing Request with a Python Agent](examples.md)
    - [Case 3 — Coordinate Specialists and Review a Borrowing Draft](agent-collaboration.md)
    - [Case 2 — Answer Borrowing-Policy Questions from Documents](knowledge-and-models.md)
- [Creative configuration checks](creative-configuration.md)
- [Architecture](architecture-overview.md)
  - [Application Setup, User Access and Integration](application-integration.md)
  - [Practice Journeys — Choose an Exercise](practice-journeys.md)
- [Compatibility and Migration](historical-compatibility.md)
  - [NovaOS 1.5 — Migration Overview](historical-compatibility.md)
    - [01 Migrating an SDK 1.x Agent](historical-compatibility.md)
    - [02 Migrating Agent Requests and Results](historical-compatibility.md)
    - [03 Migrating Agent Publication and Execution](historical-compatibility.md)
    - [04 Migration Deployment Requirements](historical-compatibility.md)
  - [NovaOS 1.5 Administration — Migration Overview](historical-compatibility.md)
    - [01 Migrating Organization and User Onboarding](historical-compatibility.md)
    - [02 Migrating Service Accounts and Credentials](historical-compatibility.md)
    - [03 Migrating Run Diagnostics and Agent Versions](historical-compatibility.md)
    - [04 Migrating Costs, Limits and Audit](historical-compatibility.md)

## Freshness and source boundaries

The package is a reviewed snapshot, not a live copy of the online manual. Current official SDK and CLI sources are linked in the setup guide. Obtain the current platform manual entry from the organization supplying your access. Follow [the complete-package update procedure](../README.md#update-the-skill) before relying on changed versions or controls.

Original operational evidence, real accounts, internal resource identifiers, private attachments and dated execution claims have been excluded. Synthetic examples teach a procedure; they are not claims that your own environment passed it.
