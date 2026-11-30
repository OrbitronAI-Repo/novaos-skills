# NovaOS terminology

Generated from the maintained glossary. Read related references for full context.

## Agent

A program that accepts input, performs a defined task, and returns a result using rules, models, tools, or a combination.

- ID: `term.agent`
- Aliases: NovaOS Agent
- Related: term.skill, term.manifest, term.release, term.installation
- Distinguish from: term.skill, term.installation, term.workflow
- Read: [concepts.md](../references/concepts.md), [build-an-agent.md](../references/build-an-agent.md)

## Agent skill

A named operation offered by a particular Agent with an input and output contract.

- ID: `term.skill`
- Aliases: Agent operation
- Related: term.agent, term.manifest, term.a2a
- Distinguish from: term.agent, term.instruction-package
- Read: [concepts.md](../references/concepts.md), [build-an-agent.md](../references/build-an-agent.md)

## Instruction skill package

A collection of guidance loaded by an assistant; loading it does not create a hosted Agent.

- ID: `term.instruction-package`
- Aliases: instruction package
- Related: term.skill, term.agent
- Distinguish from: term.agent, term.skill
- Read: [concepts.md](../references/concepts.md), [SKILL.md](../SKILL.md)

## Workflow

A connected process composed of steps, which can be built visually in Studio or assembled in code.

- ID: `term.workflow`
- Aliases: Studio workflow
- Related: term.agent, term.run
- Distinguish from: term.agent, term.run
- Read: [concepts.md](../references/concepts.md), [studio-editor-and-recovery.md](../references/studio-editor-and-recovery.md)

## Manifest

A package declaration describing an Agent's identity, interfaces, configuration, and dependencies.

- ID: `term.manifest`
- Aliases: Agent manifest
- Related: term.agent, term.skill, term.release
- Distinguish from: term.installation
- Read: [concepts.md](../references/concepts.md), [build-an-agent.md](../references/build-an-agent.md)

## Agent release version

A particular published Agent package; its approved catalog version can differ from a caller's installed version.

- ID: `term.release`
- Aliases: release, Agent version
- Related: term.agent, term.manifest, term.installation
- Distinguish from: term.installation, term.run
- Read: [concepts.md](../references/concepts.md), [release-and-version-management.md](../references/release-and-version-management.md)

## Installation instance

An Agent installation owned by a user or Service Account and identified by its Instance ID.

- ID: `term.installation`
- Aliases: installation, installed instance
- Related: term.agent, term.release, term.caller, term.instance-id
- Distinguish from: term.agent, term.release, term.run
- Read: [concepts.md](../references/concepts.md), [deployment-workflow.md](../references/deployment-workflow.md)

## Caller

The user or application identity that invokes an Agent through a supported interface in an organization.

- ID: `term.caller`
- Aliases: calling identity
- Related: term.service-account, term.installation, term.scope
- Distinguish from: term.publisher, term.installation
- Read: [authentication.md](../references/authentication.md), [interfaces-and-results.md](../references/interfaces-and-results.md)

## Publisher

The publishing identity used for an Agent release; publishing access is distinct from consumer access.

- ID: `term.publisher`
- Aliases: publishing identity
- Related: term.release, term.manifest
- Distinguish from: term.caller, term.service-account
- Read: [concepts.md](../references/concepts.md), [deployment-workflow.md](../references/deployment-workflow.md)

## Service Account

A registered application identity used by a backend to call NovaOS with its own installation and approved permissions.

- ID: `term.service-account`
- Aliases: SA, backend identity
- Related: term.caller, term.installation, term.scope
- Distinguish from: term.publisher, term.installation
- Read: [authentication.md](../references/authentication.md), [service-account-handover.md](../references/service-account-handover.md)

## Token scope

A requested and issued access scope that must be considered alongside the caller's effective grants and the intended operation.

- ID: `term.scope`
- Aliases: scope, OAuth scope
- Related: term.caller, term.service-account, term.tool, term.model
- Distinguish from: term.service-account
- Read: [authentication.md](../references/authentication.md), [service-account-handover.md](../references/service-account-handover.md)

## Platform run

A platform execution whose status and saved result are associated with a Run ID.

- ID: `term.run`
- Aliases: run, Agent run
- Related: term.run-id, term.installation, term.caller
- Distinguish from: term.release, term.installation, term.a2a-task
- Read: [concepts.md](../references/concepts.md), [interfaces-and-results.md](../references/interfaces-and-results.md)

## Run ID

The identifier returned for a platform execution and used to correlate that run with its saved result.

- ID: `term.run-id`
- Aliases: platform Run ID
- Related: term.run, term.request-id, term.instance-id
- Distinguish from: term.request-id, term.instance-id, term.a2a-task
- Read: [concepts.md](../references/concepts.md), [interfaces-and-results.md](../references/interfaces-and-results.md)

## Request reference

A reference associated with an application request that can help correlate requests, usage records, or audit events.

- ID: `term.request-id`
- Aliases: request ID, request reference
- Related: term.run-id, term.idempotency-key
- Distinguish from: term.run-id, term.instance-id
- Read: [costs-limits-and-audit.md](../references/costs-limits-and-audit.md), [verification-and-recovery.md](../references/verification-and-recovery.md)

## Instance ID

The identifier of a particular installation owned by a user or Service Account.

- ID: `term.instance-id`
- Aliases: installation ID
- Related: term.installation, term.run-id, term.service-account
- Distinguish from: term.run-id, term.request-id, term.agent
- Read: [concepts.md](../references/concepts.md), [interfaces-and-results.md](../references/interfaces-and-results.md)

## Idempotency key

A request key retained with the unchanged body when retrying the same uncertain submission where the route supports that contract.

- ID: `term.idempotency-key`
- Aliases: request key
- Related: term.request-id, term.run
- Distinguish from: term.run-id
- Read: [verification-and-recovery.md](../references/verification-and-recovery.md), [operations-and-troubleshooting.md](../references/operations-and-troubleshooting.md)

## A2A

Agent2Agent, the protocol used by the package's SDK 2.x Python examples.

- ID: `term.a2a`
- Aliases: Agent2Agent
- Related: term.a2a-task, term.skill
- Distinguish from: None
- Read: [concepts.md](../references/concepts.md), [setup-and-compatibility.md](../references/setup-and-compatibility.md)

## A2A Task

A task returned by the direct A2A interface, identified by its Task ID and containing state and artifacts.

- ID: `term.a2a-task`
- Aliases: direct A2A task
- Related: term.a2a, term.skill
- Distinguish from: term.run, term.run-id
- Read: [concepts.md](../references/concepts.md), [interfaces-and-results.md](../references/interfaces-and-results.md)

## Model

A language model used by an Agent when the task requires it, subject to supported configuration and caller access.

- ID: `term.model`
- Aliases: language model
- Related: term.agent, term.scope, term.knowledge
- Distinguish from: term.knowledge, term.tool
- Read: [knowledge-and-models.md](../references/knowledge-and-models.md), [studio-knowledge-and-connections.md](../references/studio-knowledge-and-connections.md)

## Knowledge collection

A collection of processed documents used for retrieval; successful upload alone does not prove relevant passages can be retrieved.

- ID: `term.knowledge`
- Aliases: Knowledge, document collection
- Related: term.model, term.agent
- Distinguish from: term.model, term.tool
- Read: [knowledge-and-models.md](../references/knowledge-and-models.md), [studio-knowledge-and-connections.md](../references/studio-knowledge-and-connections.md)

## Tool

An available operation an Agent can call when its identity, connection, arguments, and permitted data scope are prepared.

- ID: `term.tool`
- Aliases: tool operation
- Related: term.agent, term.scope, term.approval
- Distinguish from: term.model, term.knowledge
- Read: [tools-and-approval.md](../references/tools-and-approval.md), [studio-knowledge-and-connections.md](../references/studio-knowledge-and-connections.md)

## Runtime approval

A person's decision about an individual pending action, handled through the configured supported continuation mechanism.

- ID: `term.approval`
- Aliases: human approval, runtime decision
- Related: term.tool, term.run, term.release-review
- Distinguish from: term.release-review
- Read: [tools-and-approval.md](../references/tools-and-approval.md), [operations-and-troubleshooting.md](../references/operations-and-troubleshooting.md)

## Release review

The review process for a submitted Agent version before its release, distinct from a runtime approval for a pending action.

- ID: `term.release-review`
- Aliases: publication review
- Related: term.release, term.approval
- Distinguish from: term.approval
- Read: [deployment-workflow.md](../references/deployment-workflow.md), [release-and-version-management.md](../references/release-and-version-management.md)

## OrbitronAI

The company that presents NovaOS and related enterprise AI Agent product suites.

- ID: `term.orbitronai`
- Aliases: OrbitronAI company
- Related: term.novaos, term.agent
- Distinguish from: term.novaos, term.agent
- Read: [company-and-product.md](../references/company-and-product.md)

## NovaOS

The platform described by OrbitronAI for governed Agent operations, workflows, integrations and distribution.

- ID: `term.novaos`
- Aliases: Nova OS
- Related: term.orbitronai, term.agent, term.workflow, term.sdk, term.cli
- Distinguish from: term.orbitronai, term.sdk, term.cli, term.instruction-package
- Read: [company-and-product.md](../references/company-and-product.md), [concepts.md](../references/concepts.md)

## Python SDK

A programming library for building or calling NovaOS Agents with a compatible version and supported protocol.

- ID: `term.sdk`
- Aliases: SDK, NovaOS Agent SDK
- Related: term.novaos, term.agent, term.a2a, term.cli
- Distinguish from: term.novaos, term.cli, term.instruction-package
- Read: [company-and-product.md](../references/company-and-product.md), [setup-and-compatibility.md](../references/setup-and-compatibility.md)

## NovaOS CLI

A separately installed command-line tool for supported Agent project, build and publication operations.

- ID: `term.cli`
- Aliases: CLI, novaos-cli
- Related: term.novaos, term.sdk, term.release
- Distinguish from: term.novaos, term.sdk, term.instruction-package
- Read: [company-and-product.md](../references/company-and-product.md), [setup-and-compatibility.md](../references/setup-and-compatibility.md)

## Embedding configuration

Configuration that converts source text and queries into comparable representations for retrieval; it is separate from the answer-generation model.

- ID: `term.embedding`
- Aliases: embedding model, vector dimensions
- Related: term.knowledge, term.model
- Distinguish from: None
- Read: [knowledge-ingestion-and-answer-validation.md](../references/knowledge-ingestion-and-answer-validation.md)

## Connection

A configured relationship to an external service, with its own owner, authentication and permitted operations.

- ID: `term.connection`
- Aliases: shared connection, personal OAuth
- Related: term.service-account, term.tool
- Distinguish from: None
- Read: [connection-and-credential-lifecycle.md](../references/connection-and-credential-lifecycle.md)

## Budget policy

A spending policy whose saved value, scope and observed enforcement must be checked separately on the actual request path.

- ID: `term.budget`
- Aliases: spending cap, budget enforcement
- Related: term.caller
- Distinguish from: None
- Read: [usage-budget-rate-triage.md](../references/usage-budget-rate-triage.md)

## Request rate limit

A limit on request traffic for a defined scope; throttling an accepted job status check does not by itself establish that the job was cancelled.

- ID: `term.rate-limit`
- Aliases: throttling, 429
- Related: term.caller
- Distinguish from: None
- Read: [usage-budget-rate-triage.md](../references/usage-budget-rate-triage.md)

## Provider credential

A protected credential used by an external model or service connection; it is not the same as an application Service Account identity or permission grant.

- ID: `term.provider-credential`
- Aliases: model credential, provider key
- Related: term.model, term.service-account
- Distinguish from: None
- Read: [studio-knowledge-and-connections.md](../references/studio-knowledge-and-connections.md), [connection-and-credential-lifecycle.md](../references/connection-and-credential-lifecycle.md)

## Agent manifest

A JSON declaration of an Agent package and its runtime contract. It is separate from this instruction package snapshot and the private project review record. A2A declaration, actual handler and caller must agree.

- ID: `term.agent-manifest`
- Aliases: manifest.json, agent declaration
- Related: term.a2a
- Distinguish from: None
- Read: [manifest-guide.md](../references/developer-journey/manifest-guide.md)

## Agent loop

A bounded cycle that observes task state, selects an allowed action, checks the result and continues, requests input or stops. It may use deterministic steps; a model and persistent memory are not always needed.

- ID: `term.agent-loop`
- Aliases: reason act observe, agent execution loop
- Related: term.a2a
- Distinguish from: None
- Read: [capability-selection.md](../references/developer-journey/capability-selection.md)
