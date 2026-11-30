# Use capabilities and handle a human decision

Use this reference when an Agent needs a business tool, another Agent or a
person's decision. Prepare the actual capability and caller access before use.

## Prepare one operation at a time

Identify the permitted tool and inspect its purpose, input schema, target and
connection. Confirm the calling identity's access and permitted data scope.
For another Agent, prepare that specialist's installation or supported endpoint
and verify its returned result. A parent's accepted submission is not the
specialist's output.

A Connector, its organization authorization, a saved Connection and an active
tool are separate preparations. Tool Health reports service health; it does not
prove that a particular account or tenant can complete the required call. Test
one small read-only operation before relying on it in a larger task.

## Distinguish the decision being requested

Release review handles publication. Runtime approval concerns an individual
pending action. A request for more information is a different interaction again.
Requester confirmation does not establish approval by a separate manager.

A tool call can succeed while still waiting for a human decision. Inspect the
actual request and run before concluding that a waiting approval exists. Use only
the configured workflow's supported decision and continuation mechanism.

## Review, decide and verify

1. Confirm the agreed task, allowed destination and decision-maker.
2. While work waits, inspect the proposed operation, exact parameters and current
   destination state. Check that the change has not already happened.
3. Approve or reject through the supported control. Continue the same pending
   task when required rather than starting a duplicate write.
4. Inspect the resumed result and read the destination independently. Approval
   should produce only the intended effect; rejection should produce no
   corresponding write.
5. Reopen the saved task and confirm that decision, final output and destination
   agree. An acknowledgment alone does not prove execution.

Test approval and rejection as separate owned practice requests when those paths
are in scope. Before using a person's response as an authorization control,
confirm the application's reviewer-identity and permission checks.

For an uncertain write, read the destination before retrying. Keep account consent
separate from organization connection setup. Use [maintenance](maintenance.md)
when an existing connector's authentication expires.

## Discover, call and return useful content

Use the exact tool name returned by discovery. Inspect its description, required
fields, field types and constraints; the server's display name is not an
operation name. Replace the name, arguments and expected result together when
adapting an example. A tool visible in the catalog can still be unavailable to
the execution caller.

Inspect both the transport result and tool-reported failure. A helper returning
tool content to Python has not yet delivered it to the user: the registered
Agent skill must return the useful, checked content through its output contract.
For a source-search task, preserve relevant excerpts and their source links.
Retrieve the same saved Agent result using the intended caller to confirm it is accessible. Separately inspect the original user-visible response or downstream delivery receipt before claiming that the caller actually received it.

## Follow a specialist task to its result

Before calling another hosted Agent, identify its catalog Agent, accessible
installation, installed version and readiness under the actual caller. Installing
the coordinating Agent does not install its specialists or grant their model,
tool and resource access. An explicit installation identifier selects a target;
it does not bypass permission checks.

Keep the child task or run reference alongside the parent reference. A waiting
child or an accepted request needs its supported continuation and result lookup.
Compare the child's actual answer with the parent's final output. Ask the
integration owner about retention and restart recovery; a saved parent
conversation does not establish durable remote task storage. Check for a retained
result before submitting duplicate work after a remote task disappears.

For external research, agree the question, permitted sources and report format
first. Inspect citations for decision-critical claims, distinguish documented
facts from inference, and retain corrections and unanswered questions. A research
report informs a decision; it does not demonstrate that infrastructure was
deployed or that a private-system integration works.

## Reuse a small tool pattern

[The example guide](examples.md#reuse-the-tool-helpers-deliberately) explains
discovery, a known-file read and a fixed calculation helper. These fragments need
a configured hosted context; importing Python code does not provision a tool.

## Read a tool descriptor as an API contract

MCP separates a server exposing capabilities from the client requesting them.
One server can expose many tools. A tool is one named operation; the server's
label is not the operation name. Resources and prompts are distinct MCP
capabilities, not extra tool names.

A descriptor supplies the exact name, description and input schema. The Python
SDK's descriptor uses `input_schema`; a raw JSON descriptor can use `inputSchema`.
Check `properties`, `required`, types and constraints. A natural-language request
does not automatically provide an argument object matching the schema.

Use the same organization and execution identity for discovery and invocation.
The SDK `MCPClient` is used with the configured NovaOS connection; it is not a
universal replacement for every third-party transport. The manual's baseline
pattern is:

```python
from novaos_client_sdk.mcp import MCPClient

async def call_selected_tool(ctx, tool_name, arguments):
    async with MCPClient(headers=ctx.to_execution_context().to_auth_headers()) as mcp:
        available = await mcp.tools_list()
        selected = next((tool for tool in available if tool.name == tool_name), None)
        if selected is None:
            raise ValueError("The selected tool is unavailable to this caller.")
        result = await mcp.tools_call(selected.name, arguments=arguments)
        if result.is_error:
            raise RuntimeError("The tool did not complete successfully.")
        return result.content
```

This is a call fragment for an already permitted operation. It does not validate
all schema constraints, decide whether a write is authorized, pause for approval,
or implement automatic selection by a model. Add the real decision lifecycle
before using it for a protected operation. Return its checked useful content
through the registered Agent skill's `SkillResult`; returning to a helper's
caller does not itself deliver a final Agent answer.

## Match the capability to its preparation

| Capability | Preparation and useful check |
|---|---|
| Code execution | Configured execution service; run a fixed harmless calculation and inspect tool success and stdout |
| File storage | Authorized file operation and returned file identifier; compare downloaded content with the uploaded source |
| HTTP | Permitted destination and its required connection; inspect response content and remote authorization separately |
| Business connector | Correct connector, operation, schema, account and record; start with a designated read |
| Notification | Approved channel and recipient; inspect actual destination delivery and check for duplicates before retry |
| Another hosted Agent | Correct catalog Agent, caller-visible installation, version, readiness and child result |

The [tool helper file](example_tool_helpers.py) covers discovery, known-file reads
and a fixed calculation. Tool `success` and an embedded `isError` value both
matter. Keep detailed service errors in restricted diagnostics; do not return
credentials or unrelated records in an end-user failure message.

An HTTP call to an allowed endpoint can still fail that endpoint's own
permissions. File upload does not index Knowledge. A notification request being
accepted does not prove delivery to the intended person. Match verification to
the actual effect of each tool.

## Prepare backend capability scopes

The backend Service Account must have the approved access required to invoke its
installation and use each model, tool, connection and business record. Ask the
authorized administrator for the supported permission setup for the specific
operation. Check the account's effective access and the credentials actually
issued; a requested permission does not grant itself. Use the same account and
installation for a small permitted call. Do not use a broader identity to hide
a denial.

For an externally registered connection where supported, use its displayed
connection and operation names and the schema supplied by the integration owner.
Registration, review, organization entitlement, connection setup and personal
consent are separate conditions. Verify the returned data against the intended
source record and reopen the saved Agent result.

## Diagnose the observed error before retrying

| Observation | Next check |
|---|---|
| Tool absent from discovery | Actual caller scopes, category, organization access, Agent declarations and environment |
| Tool call fails as unknown or mismatched | Displayed operation name, supported connection, service availability and the caller's issued permissions; the error number alone is not a diagnosis |
| Missing or invalid argument | Descriptor's current required fields, types and constraints |
| Connection or record denied | Selected account, sign-in state and access to that record |
| A pending write-confirmation request | Actual pending decision and supported pause/continuation, not repeated calls |
| Child Agent has no accessible installation | Target instance and caller access; catalog discovery alone is insufficient |
| Accepted write with lost response | Read the destination and original run before any replay |

## Keep separate approval controls separate

Unknown-effect operations can be treated as writes, and a read-looking database
query can require confirmation. A server's `readOnlyHint` is not by itself a
permission guarantee. Inspect the actual operation and the deployed policy.

Follow the applicable policy for the specific caller and operation. Where a
decision is required, use the supported pending-operation and continuation flow;
where it is not, still verify authorization and the resulting effect. A saved
grant, a policy configuration or an approval acknowledgment alone does not prove
the operation succeeded. Use the [complete approval procedure](approval-decision-and-continuation.md).
