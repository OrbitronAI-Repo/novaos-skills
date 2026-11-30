# Review an action and verify approval or rejection

First [identify the current deployment and page](environment-and-ui.md). The control names below are examples: use the equivalent visible function in this deployment, confirm the selected organization and resource, and stop the affected action if the equivalent cannot be identified.

## The outcome you want

**Goal:** Understand a proposed action, make the required decision and verify what happened afterwards. The value is keeping a person in control at the point where a workflow needs a decision.

**Scenario:** A workflow proposes a change to an approved test system. The designated person checks the destination and parameters, approves or rejects, and verifies the actual destination state. A separate local SDK example below teaches requester confirmation using a fictional library request.

## Before you begin

For Studio tool approval, the builder must provide a deployed, authorized workflow, a configured tool, an identified decision-maker and a test destination that can be read independently. Confirm the approval mechanism used by that workflow. A button's visibility alone does not establish approval authority.

**Starting input:** The proposed action, target and parameters. **Completion:** A saved decision and an independently checked outcome consistent with that decision.

### Check which approval you are performing

This journey concerns a decision about an individual action during execution. A packaged MCP's publication approval is a separate administrator procedure: **Tool Reviews → Approve → Activate**, followed by **Tool Health**. Registering an external MCP endpoint uses another review path. Follow [MCP setup, approval and activation](resource-administration.md) for those procedures and their current documented limitations.

A connected, healthy tool can still stop an action to wait for a human decision even when the call itself returned successfully. Inspect the exact request and run to establish whether an actual pending decision and supported continuation exist. Do not infer a resumable pause or approval record from the response alone. Inspect the execution result and destination before treating the action as successful.

## Step 1 — Understand the tool and start the agreed task

Find the permitted tool in **Tools**, inspect its purpose and input schema, and confirm the intended target. Open the approved Studio workflow and supply the agreed test input.

## Step 2 — Inspect the action while the workflow waits

When the configured workflow pauses, inspect the proposed operation and its saved parameters. Check the destination, content and scope against the requested task. Read the destination before proceeding so you can distinguish an existing record from a new change.

**Check before continuing:** The workflow is waiting for the appropriate person, and the proposed write has not already happened. An ordinary request for more input is different from an authorization requirement.

## Step 3 — Make the explicit decision

Use the workflow's approval or rejection control. For an approval, follow the resumed execution. Test rejection using a separate request so each decision has its own clear result.

**Check before continuing:** The decision is saved and the workflow follows the expected branch. Continue the same task when the interface requests continuation; do not create a duplicate write by starting over unnecessarily.

## Step 4 — Check the destination and reopen the result

Read the destination system independently. Approval should produce only the intended change; rejection should produce no corresponding write. Reopen the task or execution record. If recovery is needed, inspect the existing destination state before retrying.

**You are done when:** The decision, task result and destination state agree, including the relevant refusal or recovery branch.

**Approval boundary:** A decision submitted through this workflow does not by itself verify that it came from the original caller. Do not use a requester's confirmation as proof of approval by a separate manager. Confirm the supported reviewer-identity and authorization controls with your application owner before relying on this workflow for that purpose.

## Understand the requester-confirmation pattern

A fictional library planner combines a Catalog availability check and a Policy check, presents the exact titles and borrowing period, and waits for the requester to confirm or cancel. For Cedar Atlas and River Notes over seven days, inspect both specialist results before accepting the draft. A confirmation means the request was reviewed; it does not create a reservation or prove manager approval.

The original multi-service demonstration and its buttons are not bundled here. Treat this paragraph as a design walkthrough, not startup instructions for an available application. The [collaboration chapter](agent-collaboration.md) explains the contracts, partial failures and persistence limits. The [bundled examples](examples.md) provide a runnable standalone Policy Agent and its real caller, plus a native Studio workflow; they do not supply the original planner interface.

To practice an actual approval or rejection journey, first obtain a deployed workflow with an identified reviewer and an independently readable synthetic destination, then follow the four steps above. Verify each branch and the same saved result. Do not claim a local requester's confirmation demonstrates Studio tool approval or manager authorization.

## Continue your work

Use [Journey 6](journey-reopen-result.md) to retain the task references and investigate failures. If a result requires further authorization or fulfilment, hand it to the appropriate owner with its current state clearly stated.

[Back to User Journeys](user-journeys.md)
