# Select capabilities for the intended task

Start with the requested input, useful output, permitted data and destination. A deterministic function is enough when the rule is known. Add a model, retrieval, tool or another Agent only when the task needs it. Each addition brings its own access, failure and verification requirements.

## Choose the smallest useful design

| Need | Read next | Confirm before using it |
|---|---|---|
| Apply a known rule or calculation | [Build an Agent](../build-an-agent.md) and [local examples](../examples.md) | Input validation, boundary cases and expected output; no model or hosted account is needed for the deterministic local example |
| Interpret or transform language | [Models, knowledge and memory](../knowledge-and-models.md) | Supported model client, available model, credential mode, output contract, token/time budget and behavior when inference fails |
| Answer from documents | [Retrieval and answer validation](../knowledge-ingestion-and-answer-validation.md) | Authorized sources, successful indexing, retrieval quality and a citation checked against the actual passage |
| Retain information across requests | [Memory](../knowledge-and-models.md) | Scope, lifetime, permitted content, successful write and fresh-request readback; a local variable is not persistent memory |
| Read or change a connected system | [Tools and human decisions](../tools-and-approval.md) | Exact tool contract, actual caller's grant, destination and side effect; inspect the destination after a write |
| Split work among specialists | [Agent collaboration](../agent-collaboration.md) | Input/output contracts, dependency order, child failures, cancellation and parent/child result readback |
| Ask a person before continuing | [Decision and continuation](../approval-decision-and-continuation.md) | Actual supported waiting/continuation protocol and authorized decision-maker; a prompt or text saying “approved” is not runtime approval |
| Track usage and operating limits | [Usage and budget checks](../journey-reopen-result.md) | Which limits are configured and enforced, what will be measured, and how the Agent stops when a limit is reached |

An **Agent loop** repeatedly reads the current task state, selects an allowed next action, inspects the result and either continues, asks for input or stops. It can have a fixed sequence. An open-ended loop is unnecessary for a fixed greeting or policy rule. Bound repeated actions and define a useful failure result before adding a loop. See [concepts](../concepts.md) and [task lifecycle](../task-guide.md).

**MCP** is a tool interface for discovery and calls. It does not grant permissions. A model call through the supported model client, an A2A call to another Agent and an MCP tool call are distinct operations; follow each operation's actual contract.

## Inspect the complete authorized catalog when needed

A static sample list is not the platform's live catalog. For an advanced request or a question about available integrations:

1. Confirm the intended environment, organization and caller with [environment recognition](../environment-and-ui.md). Local design can record catalog access as unknown and continue without hosted calls.
2. Use the current supported discovery route for that caller. The [bundled discovery helper](../example_tool_helpers.py) illustrates SDK tool descriptors for an already authorized execution context; it is not a standalone login flow. Follow [Resource access checks](../studio-knowledge-and-connections.md) when discovery or access is missing.
3. Retain all returned pages and descriptors in a private project record. A partial page, empty response, access denial and unavailable service are different observations. Never turn a failure into a claim that a capability does not exist.
4. Present categories and search over the retained catalog; keep every returned descriptor available. Select only a small relevant subset for the task. Do not call every tool to see what it does.
5. Reconfirm the selected contract and permissions before execution. Catalog visibility alone does not prove invocation rights or downstream resource access.

For each selected capability, record:

| Field | What the developer needs |
|---|---|
| Identity and source | Exact returned tool/skill name, service, descriptor version or source reference, caller scope and retrieval time in the private project record |
| Purpose | The user outcome it supports and why local code is insufficient |
| Inputs and outputs | Required fields, types, constraints, a synthetic example and what success/failure actually looks like |
| Access and prerequisites | Required role/resource grant, connection, installation, secret reference or enabled model; no secret values in the record |
| Effects and decision | Read-only or write, destination, reversibility, approval requirement and the user's authorized scope |
| Limits | Time, size, cost, pagination and rate constraints; distinguish confirmed limits from unknown ones |
| Recovery and verification | Retry safety, duplicate prevention, cancellation, saved result and downstream readback |
| Availability | Observed for this caller, unavailable, denied, partial or not checked; never infer availability from an example |

Keep full schemas and private catalog results outside the distributed instruction package. Summaries must preserve required fields and important constraints. When a descriptor is unclear, inspect the original before generating a call.

## Make failure and stopping behavior explicit

Set a task-level maximum number of steps, a deadline or time budget, and a cost limit when a priced service is used. Do not invent prices or guarantee enforcement. Record unknown cost and stop before exceeding the agreed scope. A saved limit is only configuration until its enforcement is verified.

Retry a read only when the service contract and budget allow it. Before retrying an uncertain write, inspect the destination or use the service's supported idempotency mechanism. A timeout can happen after the change succeeded. Do not repeatedly submit a purchase, message, reservation or other write to obtain a reassuring status.

Keep partial specialist results identifiable. If a tool or model becomes unavailable, return the completed portion and the unresolved requirement; substituting a different data source or identity needs its own authorization. See [recovery](../verification-and-recovery.md).

A design review can confirm these choices are documented. Only an executed task and independent saved/downstream readback demonstrate their behavior. Keep design, local trial, hosted runtime and publication outcomes separate in the [project record](../../assets/project-review.template.json).
