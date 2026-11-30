# Review an action and verify its outcome

Use this guide for a workflow's configured human decision about an individual action. A release review, an ordinary request for missing input and a runtime approval are distinct. Confirm the supported mechanism, authorized decision-maker, permitted tool and a destination that can be read independently. A visible control alone does not establish approval authority.

## Before deciding

1. Start the agreed task through the intended caller. When the configured workflow waits, inspect the proposed operation, destination, content, parameters and scope against the request.
2. Read the destination before deciding so an existing record is not mistaken for a new effect. Confirm the workflow is waiting for the appropriate decision and the proposed change has not already occurred.
3. A tool call can succeed while still waiting for a human decision. A successful response alone does not show that an approval request is waiting or that the action completed. Verify the current pending request and its run through the configured workflow before deciding or continuing.

## Decide, continue and read back

Use the supported approval or rejection control and confirm the decision is saved. Continue the same pending task when required; inspect its resumed execution rather than starting a duplicate write. Test rejection in a separate owned practice request when that path is in scope.

Reopen the task or execution and independently inspect the destination. The decision, saved result and destination state should agree: approval should produce only the intended effect, while rejection should produce no corresponding write. If the result is uncertain, inspect the existing task and destination before retrying.

The user-manual chapter *Review before an action proceeds* cautions: “A button's visibility alone does not establish approval authority.” Requester confirmation also does not prove that a separate manager approved; confirm reviewer identity and authorization controls with the application owner before relying on them.

A separate fictional library practice example produces a reviewed request and explicitly creates no reservation. It is not proof of a Studio tool write or manager-approval routing. See [tools and approval](../references/tools-and-approval.md) and [verification and recovery](../references/verification-and-recovery.md).

## Build the complete continuation path

A protected-operation integration needs more than a tool-error handler:

1. Recognize approval-required output separately from a terminal execution error.
2. Preserve the pending tool, arguments and progress, and create the runtime's
   supported persisted request for human input.
3. Present the exact current operation to the authorized decision-maker.
4. Submit the explicit decision through that execution path's supported control.
5. Resume the same logical work with its authorized context; handle rejection
   without performing the protected effect.
6. Publish the continued operation and final result, then independently reopen
   the same task/conversation and inspect any external destination.

A helper acknowledging a request does not establish a durable pause. A local
boolean does not authorize a hosted tool. A terminal failed task is not recovered
merely by sending an approval signal. Verify the actual paused state before
showing a decision control and the resumed result afterward.

## Correlate the decision with the exact pending operation

A hosted run, native conversation/thread and local A2A task are different
identities. Obtain each value from the authoritative record. Do not substitute
a chat application's conversation ID for the native thread, or a local Task ID
for a platform Run ID.

The supported native decision route takes an explicit approved/rejected value.
An ordinary message such as “yes” is approval only if the application's verified
integration converts it into the required native decision for the current
request. Confirm that the decision is made by a supported and authorized human reviewer.

Before deciding, confirm that the current pending operation, authorized reviewer and destination match the request. Use the application's supported correlation controls and inspect the saved decision and destination afterward.

If the response is uncertain, check the existing task, decision receipt and destination before retrying. Use the application's supported retry or idempotency procedure; if the outcome cannot be determined, ask the operator to resolve it before attempting another write.

## Handle Service Account work through its supported route

| Need | Required actor and check |
|---|---|
| Reply to an input question | Application collects the intended user's answer and continues the same SA run |
| Ordinary write covered by an exact-tool grant | Authorized administrator verifies that SA's grant and remaining access requirements |
| Separate human approval or write confirmation | Supported decision owner, pending-call correlation and continuation for that background run |

Keep the Service Account record identifier distinct from its OAuth client ID.
Provide the authorized operator with the organization, installation/version,
exact discovered tool, operation, designated destination, redacted error and
current run state. Verify the saved configuration, newly issued scopes and a
bounded actual operation separately. A stored grant is configuration evidence,
not evidence that the tool executed.

A background confirmation can need the current pending call's own identifier.
Do not move an SA token to a human endpoint, replace it with an unrelated human
token, or treat an input reply as tool approval. If a background run has no
supported human ownership/continuation route, preserve its state and resolve
that integration before proceeding.

## Verify the decision failure cases

Before relying on the integration, exercise approval, rejection, a later
independent approval, a stale/concurrent decision and uncertain delivery. Compare
saved state and destination effects for every case. A waiting state means the
run needs input or authorization. Read the current request instead of selecting
a flow from the state label alone.

If a run completed while a conversation still displays an old waiting prompt,
compare the authoritative run output with the saved conversation and report the
mismatch. Do not create a duplicate write to make the display appear current.
A failed, cancelled or expired run needs diagnosis and the documented recovery
path. Keep each original failure when recording a successful retry.
