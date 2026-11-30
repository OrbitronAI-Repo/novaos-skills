# Complete NovaOS user manual

Start with no assumed product knowledge. Read one chapter at a time, or follow a task route. The deployment workstation procedures in this package support macOS only. The Python baseline is SDK 2.x / A2A; platform features and permissions must be checked in the intended environment.

## How this manual is organized

A chapter contains the full reusable procedure: purpose, prerequisites, actions, outputs, failure handling and verification. A focused card routes a specific symptom to that chapter. Definitions live in the glossary. All chapters, cards and examples are in one `references/` folder; scripts contain only local helpers.

A source page can feed multiple chapters, and several source pages can form one chapter. This avoids copying the same permission rule into every guide. The [coverage inventory](manual-coverage.json) accounts for all seventy-nine captured source pages, including eleven migration pages. It records consolidation and exclusions; it does not claim that every private attachment or historical command was reproduced.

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
- [Manual, PDFs and visual briefs](publication-guide.md)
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
- [Native JSON and code examples](examples.md)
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
- [Deployment prerequisites and acceptance](deployment-readiness.md)
- [Configuration, Secrets and policy](installation-configuration.md)
- [Creative Agent configuration](creative-configuration.md)
- [Complete backend Service Account journey](service-account-handover.md)
- [Saved-answer evaluation](evaluation.md)
- [Logs and troubleshooting](run-diagnostics.md)

## Administration

- [Organization and user administration](organization-access.md)
- [Provisioning and first administrator](organization-onboarding.md)
- [User onboarding](user-onboarding.md)
- [Developer invitation and side effects](developer-invitations.md)
- [Enterprise SSO](enterprise-sso.md)
- [Sign-in and organization selection](sign-in-and-organization.md)
- [Roles, revocation and offboarding](role-lifecycle.md)
- [Org Console](organization-console.md)
- [Models, connectors and runtime resource access](resource-administration.md)
- [Account and access handover](account-handover.md)
- [Credential rotation and recovery](credential-recovery.md)
- [Publisher permissions](publisher-governance.md)
- [Release and installed version](release-and-version-management.md)
- [Spend and budgets](costs-limits-and-audit.md)
- [Request limits](rate-limits.md)
- [Audit and entity trails](audit-trails.md)

## Architecture, integration and practice

- [Components and execution paths](architecture-overview.md)
- [Application integration and end-user flow](application-integration.md)
- [Training and delivery](learning-and-delivery-handover.md)
- [Twenty-eight guided exercises](practice-journeys.md)
- [Verify and recover safely](verification-and-recovery.md)

## Focused cards and terminology

- [Missing account permissions](account-access.md)
- [Missing Publisher](publisher-access.md)
- [Release and caller access](release-and-caller-access.md)
- [Synthetic access scenarios](new-account-journey.md)
- [Connection lifecycle](connection-and-credential-lifecycle.md)
- [Budget and throttling diagnosis](usage-budget-rate-triage.md)
- [Retrieval validation](knowledge-ingestion-and-answer-validation.md)
- [Authentication reference](authentication.md)
- [Maintenance](maintenance.md)
- [Terminology](glossary.md)
- [Find and refresh knowledge](lookup-and-freshness.md)

## Complete source page tree

This tree includes all 79 pages of the maintained user manual: 8 top-level pages and 71 child pages, with up to four levels of nesting. Each link opens the corresponding portable chapter or card. Migration pages explain the route to current instructions; they do not preserve obsolete deployment commands.

The source manual contains three reviewed teaching illustrations. Images are not bundled in this instruction package; use the current authorized manual where an illustration is needed.

- [Welcome to NovaOS](company-and-product.md)
  - [Current Manual and Visual Guides](publication-guide.md)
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
  - [07 Worked Example — Grounded Library Answers](examples.md)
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
    - [Hosted Delivery Checklist](deployment-readiness.md)
    - [Deployment Requirements and Limitations](deployment-readiness.md)
    - [Agent Installation Configuration — Fields, Models and Secrets](installation-configuration.md)
    - [Evaluate saved Agent outputs](evaluation.md)
  - [08 Troubleshooting and Maintenance](run-diagnostics.md)
  - [09 Multi-Agent Library Requests](agent-collaboration.md)
  - [10 Connect Your Application with a Service Account](service-account-handover.md)
  - [11 External Agent Collaboration](agent-collaboration.md)
  - [Build a Hosted Agent — Concepts and Learning Path](learning-path.md)
    - [Case 1 — Check a Borrowing Request with a Python Agent](examples.md)
    - [Case 3 — Coordinate Specialists and Review a Borrowing Draft](agent-collaboration.md)
    - [Case 2 — Answer Borrowing-Policy Questions from Documents](knowledge-and-models.md)
- [Administration](#administration)
  - [01 Administration — Organizations and User management](organization-access.md)
    - [01 Onboarding](organization-onboarding.md)
      - [01 Organization Onboarding](organization-onboarding.md)
      - [02 User Onboarding](user-onboarding.md)
      - [03 Invite a Developer and Complete First Access](developer-invitations.md)
      - [04 Configure Enterprise SSO](enterprise-sso.md)
      - [05 Sign In and Choose Your Organization](sign-in-and-organization.md)
      - [06 Role Changes, Transfers and Offboarding](role-lifecycle.md)
      - [07 Prepare Models, Connectors and Connections](resource-administration.md)
        - [Creative Agent Configuration — Fields and Checks](creative-configuration.md)
      - [00 Arrange the First Platform Administrator](organization-onboarding.md)
    - [02 Daily Administration](#administration)
      - [01 Maintain a Service Account](service-account-handover.md)
      - [02 Credential Expiry and Recovery](credential-recovery.md)
      - [03 Diagnose Runs and Logs](run-diagnostics.md)
      - [04 Agent Version Management](release-and-version-management.md)
      - [05 Spending and Budgets](costs-limits-and-audit.md)
      - [06 Request Limits and Throttling](rate-limits.md)
      - [07 Publisher Resource Access](publisher-governance.md)
      - [08 Audit and Activity Trail](audit-trails.md)
    - [03 Organization Console — Manage Your Organization](organization-console.md)
    - [Organization Access and Handover](account-handover.md)
- [Architecture](architecture-overview.md)
  - [Application Setup, User Access and Integration](application-integration.md)
- [Training and Handover](learning-and-delivery-handover.md)
  - [Deployment Readiness and Handover Checklist](deployment-readiness.md)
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
