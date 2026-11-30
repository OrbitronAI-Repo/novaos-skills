# Request and verify research from an external Agent team

First [identify the current deployment and page](environment-and-ui.md). The control names below are examples: use the equivalent visible function in this deployment, confirm the selected organization and resource, and stop the affected action if the equivalent cannot be identified.

## Turn a deployment question into a sourced decision brief

**Who this helps:** A team evaluating how to deploy an external Agent and needing an evidence-based implementation discussion.

**The task:** Find the deployment steps, authentication requirements, task-persistence limits and production caveats for an A2A Agent on Cloud Run. The permitted material for this example is public ADK/A2A/Cloud Run documentation.

**What the user gets:** A research report with source references, fact-check corrections and explicit limits, returned to the same NovaOS conversation. The team can use the reviewed material to choose an approach and assign the remaining implementation questions.

A configured NovaOS Agent can exchange a task and result with a compatible external Agent. The integration must provide the required protocol, supported operations and authorization; installing an unrelated Agent does not create that connection.

**Follow the case:** Confirm the installed liaison → submit one bounded research question → inspect the report and checks → reopen the saved result and use it in the team's decision.

Run the suggested exercise only after the integration owner confirms the required setup, then inspect your own returned report.

## Get a research result from external Agents

Ask one NovaOS Agent to coordinate a defined research task with a compatible external team and bring the result back into the same conversation. In this example, the installed research Agent asks an external team to gather sources, analyze them and check the findings.

The supported protocol, operations and authorization must match the remote service. Ask the integration owner how to follow a submitted task. Do not assume streaming or push notifications are available for this example.

## Before you begin

1. Confirm the environment, organization and installed liaison version with the person who provided it.
2. Ask the integration owner to verify the remote Agent Card, endpoint, skill, supported operations, network access and dedicated remote credential. Keep credentials out of prompts and recordings.
3. Use the approved public source scope for this tutorial. Decide what the report must contain before submitting the question.
4. If the liaison is not installed, follow [Publish and Run](deployment-workflow.md) with the integration owner. A generic Marketplace Agent is not automatically connected to this team.

## Step 1 — Open the installed liaison

In the intended organization, open **Marketplace → Installed Agents**, locate the research liaison supplied to you and choose **Open Agent**. Check the name and installation supplied by your integration owner; availability can differ by environment.

## Step 2 — Submit a bounded question

State the question, permitted sources and expected form of the answer. A suitable new exercise is:

> Using only the approved public ADK, A2A and Cloud Run sources, explain how to deploy an A2A Agent on Cloud Run. Produce a decision brief with deployment steps, authentication requirements, task-persistence limits and production caveats. Cite the source for each material claim, separate documented facts from inference, and list questions that need follow-up.

Choose the send control and keep the resulting task or conversation reference. Use only the agreed source scope and do not include credentials or private documents in this prompt.

## Step 3 — Inspect the collaboration result

Follow the status supported by this Agent. Keep the conversation and task references returned for your request. Ask the integration owner to use the corresponding remote task references when investigating an incomplete result.

If the report is displayed as JSON, inspect the actual report text and source references or ask the integration owner for a readable output. A completed status is not a substitute for those contents.

## Step 4 — Check the report and reopen it

Read the findings, cited sources, fact-check corrections and stated limits. Confirm that the report answers the question. Then reopen the same conversation from the history list and compare the saved result.

**Expected outcome:** A reusable research report linked to the original request and external tasks. The example's remote task state may be lost after the external service restarts. Ask the integration owner about supported retention and recovery before relying on a task for continuing work.

## Use the report in a real decision

The useful result is a reviewed answer to the starting question. Before reusing it:
1. Confirm the report covers deployment, authentication, persistence and production limits.
2. Open the cited source for each decision-critical claim. Keep corrections and unanswered questions visible.
3. Reopen the same NovaOS conversation and check that the saved report matches the result you reviewed.
4. Use the brief in your team's implementation review. Record the chosen approach, the evidence it relies on, and an owner for each unresolved question in your normal decision document.

**Use the completed report:** Reuse the checked findings and cited sources in a human decision. This research exercise does not itself deploy infrastructure or connect private customer systems.

**Measure the value in your own workflow:** Track time from question to a reviewed brief, material claims supported by sources, and unresolved questions assigned to an owner. Compare with your previous preparation process before publishing a time-saving or commercial-impact figure.

## Use the appropriate integration guide

For a backend application calling NovaOS, follow [Connect Your Application — Service Accounts](service-account-handover.md). Use the interface supported in your environment and an installation owned by that application account. Outbound research with external Agents does not establish that an inbound application call is configured.

For a local A2A and requester-confirmation exercise, use [Multi-Agent Library Requests](agent-collaboration.md), which explains the contracts and links the bundled policy and workflow examples. Its local behavior is separate from this external research integration.

## If you get stuck

*   **The Agent opens but the remote request is rejected:** check the remote authentication scheme, permitted input and configured endpoint with the integration owner.
*   **A task remains waiting:** provide the requested input to that task; do not label it completed.
*   **A remote task disappears after restart:** ask the integration owner whether the task can be recovered. Check for a retained report before submitting duplicate work.
*   **The run completes without a useful answer:** inspect the artifact and downstream errors, then compare every required field with the request.
*   **An inbound call reports SERVICE\_ACCOUNT\_REQUIRED:** use the approved backend Service Account integration.

## Complete this journey

**You are done when:** Your original question, the final report and the saved conversation correspond. Review the report's sources and limitations before using it. The integration owner can correlate the NovaOS run with the remote supervisor and specialist tasks.

**Continue:** Use [Journey 4](journey-known-document.md) when the answer must come from a designated internal document. Use [Journey 5](journey-review-before-action.md) when a later action needs a person's decision. These are separately configured workflows, not an automatically connected pipeline.

[Back to User Journeys](user-journeys.md)
