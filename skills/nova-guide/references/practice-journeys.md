# Practice NovaOS through twenty-eight guided journeys

First [identify the current deployment and page](environment-and-ui.md). The control names below are examples: use the equivalent visible function in this deployment, confirm the selected organization and resource, and stop the affected action if the equivalent cannot be identified.

Choose an exercise that matches your role, configured resources and intended outcome.

## Prepare one exercise

1. State the result you need and choose a small synthetic input.
2. Confirm the organization, actual caller, permissions, supported interface and required resources in the linked guide.
3. Agree an expected result and a relevant failure or recovery case.
4. Follow the sequence below, inspect the output and reopen the same result. For external writes, read the destination independently.
5. Record any unmet prerequisite or unexpected behavior and use the linked recovery instructions before repeating a write.

### 1\. Organization onboarding and enterprise sign-in

**Goal:** A new colleague signs in to the intended organization.

**Sequence:** Organization setup, invitation, first sign-in, and sign-out/re-entry.

**Guide:** Ask the administrator for the assigned organization and sign-in route, then follow [first access](journey-first-access.md).

### 2\. Find your work in Org Console

**Goal:** Owner-only and Tenant-admin-only identities enter their own Manage area; a global Developer enters Build. A Platform Admin without target-organization membership does not gain Manage access.

**Sequence:** Tenant, role-specific entry, selected module, and permitted result.

**Guide:** [Identify the organization and page](environment-and-ui.md)

### 3\. Invite members and maintain roles

**Goal:** Invite a colleague with the agreed role and verify first access.

**Sequence:** Actor/organization, blank form, authorized submission, recipient role read-back immediately after sending and before acceptance, acceptance, and actual recipient access. Compare direct assignment, Owner restrictions and cancellation/revocation behavior.

**Guide:** [Identify the organization and page](environment-and-ui.md)

### 4\. Manage an organization Service Account

**Goal:** Prepare a machine identity limited to the organization.

**Sequence:** Organization administrator identity, create form, allowed machine role and creation limits, saved account, organization ownership check, then the actual Service Account installation/call in the related exercise.

**Guide:** [Application callers and installations](application-integration.md)

### 5\. Run an installation owned by a Service Account

**Goal:** A backend calls its own greeting installation.

**Sequence:** Caller identity, owned installation, request, and matching saved run.

**Guide:** [Application callers and installations](application-integration.md)

### 6\. Maintain Publisher Profile

**Goal:** Save an approved organization bio and reopen it.

**Sequence:** Confirm your organization and Owner/Tenant admin role → open Publisher Profile → edit a permitted public field → save → reopen and check the same value.

**Guide:** [Identify the organization and page](environment-and-ui.md)

### 7\. Build and deliver an A2A Agent

**Goal:** Send Maya to a locally running greeting skill.

**Sequence:** Approved package, Agent Card, actual call, and task result.

**Guide:** [Existing manual guide](examples.md)

### 8\. Install and run the intended version

**Goal:** Open the expected version and inspect its greeting.

**Sequence:** Published version, installation, input, and saved result.

**Guide:** [Existing manual guide](deployment-workflow.md)

### 9\. Collaborate with an external Agent team

**Goal:** One public research question returns a specialist report.

**Sequence:** Installed liaison, input, remote task chain, report, and saved read-back.

**Guide:** [Illustrated guide](agent-collaboration.md)

### 10\. Call through a configured inbound A2A interface

**Goal:** Use an external client with an inbound A2A endpoint and supported contract supplied for your deployment.

**Sequence:** Confirm the endpoint, caller authorization and supported operations with the deployment administrator → follow that supplied contract → inspect the returned task/artifact. The outbound collaboration example and Service Account Run API do not configure an inbound A2A endpoint.

**Guide:** [External Agent Collaboration](agent-collaboration.md)

### 11\. Sign in and select the organization

**Goal:** Open the intended workspace with your own account.

**Sequence:** Complete the supported sign-in → select the organization → check the available entry points → sign out → sign in again and confirm the same access.

**Guide:** [Sign-in and caller identity](authentication.md)

### 12\. Approve or reject a Studio MCP action

**Goal:** Approve one permitted test write; reject a separate run.

**Sequence:** Pending action/arguments, decision, resume, and external effect or absence.

**Guides:** Use [review an action](approval-decision-and-continuation.md) for a pending decision and its outcome. Use [Studio modules](studio-modules.md) for the block reference.

### 13\. Recover work without duplicate effects

**Goal:** Reopen a pending decision and continue only once.

**Sequence:** Original task, interruption, saved decision within the supported task lifetime, and destination read-back. Restart recovery requires configured persistent task storage; the starter in-memory example does not supply it.

**Guide:** [Existing manual guide](interfaces-and-results.md)

### 14\. Upload and process a Knowledge document

**Goal:** Obtain the fictional exercise document from the workspace owner.

**Sequence:** Library, upload, processing result, and actual retrieved passage.

**Guide:** [Existing manual guide](studio-knowledge-and-connections.md)

### 15\. Use models and Knowledge in Studio

**Goal:** Ask the borrowing period and inspect 14 days with its quotation.

**Sequence:** Selected resources, input, answer, and source comparison.

**Guide:** [Use a prepared known-document exercise](journey-known-document.md)

### 16\. Choose a prepared Knowledge collection

**Goal:** Use the intended collection without creating an unnecessary duplicate.

**Sequence:** Confirm the existing collection with your administrator → select it → check document processing → search with a known question → compare the returned passage with the source.

**Guide:** [Knowledge and Connections](studio-knowledge-and-connections.md)

### 17\. Handle document parsing and timeouts

**Goal:** Inspect a failed parse before correcting and retrying the file.

**Sequence:** File input, bounded failure, correction, and processed/retrieved result.

**Guide:** [Existing manual guide](studio-knowledge-and-connections.md)

### 18\. Check whether retrieval supports the answer

**Goal:** Compare a returned passage with the document before using an answer.

**Sequence:** Choose the prepared collection → ask a question with a known answer → inspect the passage → compare exact wording and source → try a question outside the document.

**Guide:** [Use a prepared known-document exercise](journey-known-document.md)

### 19\. Discover a tool and verify its output

**Goal:** Read documentation through an allowed MCP search tool.

**Sequence:** Catalogue/schema, configured input, tool output, and source link.

**Guide:** [Existing manual guide](tools-and-approval.md)

### 20\. Control organization model access

**Goal:** Review or change the intended model and test actual access.

**Sequence:** Organization administrator and Manage model-override entry, Model ID, Health/Status, saved setting, and allowed/denied real caller operation. Distinguish the Build model catalog.

**Guide:** [Identify the organization and page](environment-and-ui.md)

### 21\. Review budgets, usage and cost

**Goal:** Reopen a monthly limit and reconcile one task with usage.

**Sequence:** Authorized operator, organization/time range, saved override, task usage, and controlled enforcement behavior. Service Account creation limits and the budget override editor are separate checks.

**Guide:** [Usage and budget checks](journey-reopen-result.md)

### 22\. Prepare an application caller

**Goal:** Call the intended installation from your backend.

**Sequence:** Confirm the Service Account and its installation → configure server-side credentials → submit a small request → inspect and retrieve the same result.

**Guide:** [Application callers and installations](application-integration.md)

### 23\. Complete the supported user registration

**Goal:** Give a colleague access through the configured identity route.

**Sequence:** Confirm the sign-in or registration method with the platform administrator → follow the supported invitation or registration route → complete first sign-in as the recipient → check actual access.

**Guide:** [First access](journey-first-access.md)

### 24\. Review a publication using its actual status

**Goal:** Inspect a submission and its available scan evidence before deciding.

**Sequence:** Submission, review evidence or missing scan, decision, and resulting availability.

**Guide:** [Existing manual guide](deployment-workflow.md)

### 25\. Trace a result through logs and audit

**Goal:** Find a failed run and its corresponding activity.

**Sequence:** Authorized reviewer, organization/time, run, relevant event, and actual output or error. A pure organization administrator may need a platform reviewer to complete the audit handover.

**Guide:** [Diagnose a run](operations-and-troubleshooting.md)

### 26\. Read names, times and counts correctly

**Goal:** Match a displayed Agent, timestamp and count to the underlying record.

**Sequence:** Current context, displayed value, source record, and refreshed comparison.

**Guide:** [Identify the organization and page](environment-and-ui.md)

### 27\. Choose and validate the Agent interface

**Goal:** Call the interface supported by your deployed Agent.

**Sequence:** Confirm the A2A endpoint and compatible client → submit a valid request → inspect the task and output → try an invalid request → correct it and retrieve the result.

**Guide:** [Existing manual guide](interfaces-and-results.md)

### 28\. Remember a fact across conversations

**Goal:** Retain one synthetic fact for later use by the intended Agent.

**Sequence:** Choose scope and lifetime → write the fact → check the stored record → open a new conversation with the same Agent and caller → verify exact recall → delete your test record → verify absence.

**Guide:** [Models, Knowledge and Memory](knowledge-and-models.md)

## Continue
[Complete user journeys](user-journeys.md) · [Deliver and verify an Agent](journey-deliver-and-use.md)

## Continue from practice to a complete Agent example

If you want one end-to-end learning path rather than an individual capability exercise, start with [Build a Hosted Agent — Concepts and Learning Path](learning-path.md). It connects the existing rule-checking, document-answering and specialist-coordination cases without requiring a separate copy of their instructions.

Choose the result you need:

*   A clear rule decision: [Python request checking](examples.md).
*   An answer supported by a document: [Python document answers](knowledge-and-models.md) or [a prepared Studio exercise](journey-known-document.md).
*   A reviewed draft assembled from specialist checks: [Specialist coordination and requester review](agent-collaboration.md).
*   A sourced report returned by a configured external team: [External research](agent-collaboration.md).

For any selected case, prepare its own prerequisites, use the documented input, inspect the actual output and reopen that result. Follow [Evaluate saved Agent outputs](evaluation.md) when you need to compare a model-generated answer with requirements written before execution. Keep a rule-based check, a model-answer evaluation and a complete application outcome as separate checks.
