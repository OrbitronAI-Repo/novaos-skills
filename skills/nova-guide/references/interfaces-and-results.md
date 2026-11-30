# Choose the interface and retrieve its result

Use this reference when calling an Agent directly or through an installed NovaOS
instance. An interface determines request fields, identity and result retrieval.

| Calling route | Select the operation | Keep for retrieval |
|---|---|---|
| Python A2A `Client.send_message` | `skill_id` argument | Returned A2A Task ID, read with `get_task` |
| Signed-in application `GatewayClient.execute` | Check the installed interface contract; this SDK method has no `skill_id` parameter | Platform Run ID and the supported user result view |
| Backend Service Account | Use the provider's supported customer-facing client/API contract for that account | Platform Run ID, read through the same account's supported service interface |

The public [SDK calling guide](https://orbitronai-repo.github.io/novaos-agent-sdk/guides/invoking-agents/) documents the application route. Obtain the separate hosted Service Account contract from the deployment owner; do not substitute a user-authenticated client or invent an endpoint.

Where the selected interface accepts a skill selector, use the installed release's actual skill ID. Keep catalog Agent ID, installation
Instance ID, platform Run ID and direct A2A Task ID distinct. A user-authenticated
example cannot be converted into the Service Account interface by replacing only
its bearer token.

## Read the actual answer

For a direct A2A call, check the returned object and Task state before reading
artifacts. Inspect the useful text or structured output, then call `get_task`
with that returned ID and compare the result.

For a platform call, keep the accepted Run ID with the application request.
Follow the execution to its final state and read its actual output. When using
a stream, handle failure and cancellation and detect a stream ending without a
successful final result. Reopen the same saved run as the same authorized caller
and organization. Compare its installation, status and output.

A successful business result must answer the original request. A completed
processing state can contain a refusal or a downstream error. For a required
external write, inspect that destination separately.

## Backend and end-user checks are separate

A direct Service Account call checks the backend integration. Follow it with an
intended user's task through the application's own interface. Confirm application
sign-in, organization, request ownership, visible output and saved result.
An application that never creates a run has a different problem from an Agent
run that returns the wrong answer.

If a call times out, inspect the existing identifier before resubmitting. Use
[verification and recovery](verification-and-recovery.md) for the next check.

## Check files and structured output

An artifact is output returned with a task; a stored file is a separately
retrievable object. Read the actual response contract before treating a JSON
wrapper, file identifier or download link as the answer. Inspect required fields,
useful text and any embedded error.

When the configured runtime provides file storage, start with a small approved
text file. Keep the identifier returned by the successful upload, download that
identifier in the same authorized context and compare the contents with the
original. If it is missing or inaccessible, check the identifier and caller
before trying a different account. An upload does not automatically add the
file to a searchable Knowledge collection.

Ask the delivery owner how this entry retains results. Reopen the same saved
request and compare its output with what you reviewed. If the entry does not
retain results, use its documented export procedure; keeping a separate copy
does not prove that the application saved it.

## When the user cannot inspect runs

Start with the visible task or conversation, current state, expected answer and
redacted error. Provide requested information in that same task; use the
designated review route if it requires approval. If access fails before a run
exists, keep the application request reference and failed step instead of
inventing a Run ID.

Give the delivery or support owner only the relevant reference, intended
organization, approximate time and expected result. They can compare the
application request with the authorized backend run. Check any external record
before retrying a potentially completed action, then reopen the corrected result.

## Stream, continue and cancel a task

A normal response, streaming frames and saved task retrieval are different ways
to observe work. Streaming support does not automatically provide push callbacks,
restart persistence or authorization to resume a hosted operation.

### Read a stream through its final result

Use this with the running local greeting example. The caller supplies its
approved `agent_url`; the package supplies no address. Keep the task identifier
if it arrives before an error or closed stream.

```python
from novaos_client_sdk import Client, TaskState
from novaos_client_sdk.a2a_events import is_last_frame
from novaos_client_sdk.a2a_task import Task

async def streamed_greeting(agent_url, remember_task_id=None):
    async with Client(base_url=agent_url) as client:
        final = None
        task_id = None
        async for event in client.send_streaming_message("Nova", skill_id="greet"):
            event_id = event.id if isinstance(event, Task) else getattr(event, "task_id", None)
            if event_id:
                task_id = event_id
                if remember_task_id is not None:
                    remember_task_id(task_id)
            if is_last_frame(event):
                final = event
        if final is None or getattr(final, "status", None) is None or final.status.state != TaskState.COMPLETED:
            raise RuntimeError("The greeting did not finish successfully.")
        if task_id is None:
            raise RuntimeError("The stream did not return a task identifier.")
        saved = await client.get_task(task_id)
        if saved.status.state != TaskState.COMPLETED or not saved.artifacts:
            raise RuntimeError("The saved greeting is incomplete.")
        return saved.artifacts[0].text
```

Pass a caller-owned callback such as `known_task_ids.append` to retain identifiers as frames arrive. If streaming raises or ends early, use the most recent captured ID with a new authorized client to inspect the existing task before deciding whether to retry. If no ID arrived, inspect the request outcome through the supported correlation route; do not assume it created no work.

A stream that closes without a final result is not success. Read the known task
before resubmitting. An input-required final frame means the task is waiting.

### Implement local requester confirmation

Add this fragment before the endpoint setup in a copy of the greeting server,
then restart that copy. It requests input and returns a message; it performs no
business write and is not a hosted tool-approval service.

```python
@agent.skill("confirmation", description="Request local tutorial confirmation")
async def confirmation(ctx, input_text):
    if input_text.strip().lower() == "confirm":
        return SkillResult(output="Confirmed.")
    return SkillResult(output="Reply confirm to continue.", status="WAITING_USER")
```

The client must keep the original task and context together:

```python
from novaos_client_sdk import Client, TaskState

async def confirm_same_task(agent_url, context_id):
    async with Client(base_url=agent_url) as client:
        task = await client.send_message(
            "Please continue", skill_id="confirmation", context_id=context_id
        )
        if task.status.state != TaskState.INPUT_REQUIRED:
            raise RuntimeError("Expected a waiting task.")
        waiting = await client.send_message(
            "not yet", skill_id="confirmation", context_id=context_id, task_id=task.id
        )
        if waiting.id != task.id or waiting.status.state != TaskState.INPUT_REQUIRED:
            raise RuntimeError("The original task did not remain waiting.")
        done = await client.send_hitl_response(
            "confirm", context_id, task_id=task.id, content="confirm", skill_id="confirmation"
        )
        saved = await client.get_task(task.id)
        if done.id != task.id or saved.status.state != TaskState.COMPLETED:
            raise RuntimeError("The original task did not complete.")
        return saved.artifacts[0].text
```

For cancellation, create a separate waiting request. Call
`await client.cancel_task(task.id)`, then `await client.get_task(task.id)` and
check `TaskState.CANCELED`. Do not cancel a task already completed. Keep a
cancellation request distinct from an undo of effects already performed.

### Follow work without inventing delivery guarantees

Use `get_task` for bounded polling, `list_tasks` only as supported by the target,
and `subscribe_to_task` where subscriptions are offered. Preserve the original
identity across reconnects. Push notifications need a target that advertises
them and an authorized, reachable callback; a successful local stream does not
establish either prerequisite. Use polling when no callback is configured.

An `AUTH_REQUIRED` response calls for the real account sign-in or connection
flow. A normal confirmation reply cannot satisfy it. For hosted approval, use
[the native decision lifecycle](approval-decision-and-continuation.md), not the
local demonstration's string comparison. The default local task store does not
survive restarting the server; persistence must be configured and tested when
it is part of the delivery contract.
