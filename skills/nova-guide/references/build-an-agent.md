# Build an Agent from first input to a verified result

For a guided first project or an existing-project review, start with [the developer journey](developer-journey/native-guidance.md). Every runnable Agent needs an [A2A manifest](developer-journey/manifest-guide.md), including a local example. Run the [stage-specific project check](developer-journey/project-preflight.md) before execution; use the official validator separately for deployment.

Use this chapter to build with Python and SDK 2.x / A2A. It covers the complete
local learning path and the preparation needed before hosted delivery. You can
start without a NovaOS account, Publisher, model key or CLI by using the bundled
local example. Hosted services and publishing require separate access.

## Chapter map

1. [Choose the task and implementation](#choose-the-task-and-implementation)
2. [Prepare the project](#prepare-the-project)
3. [Understand a complete Agent](#understand-a-complete-agent)
4. [Define input, output and failure](#define-input-output-and-failure)
5. [Run, call and retrieve](#run-call-and-retrieve)
6. [Validate structured data](#validate-structured-data)
7. [Compose work and add capabilities](#compose-work-and-add-capabilities)
8. [Follow a longer task](#follow-a-longer-task)
9. [Evaluate known examples](#evaluate-known-examples)
10. [Prepare a hosted release](#prepare-a-hosted-release)
11. [Troubleshoot the first failing boundary](#troubleshoot-the-first-failing-boundary)
12. [Finish with a delivery record](#finish-with-a-delivery-record)

Keep [the example file guide](examples.md) open for the downloadable Python
files. Use the links below for the full capability procedures,
not only their introductory summaries.

## Choose the task and implementation

An Agent is an executable application. An Agent skill is one operation exposed
by that application; this instruction package is a separate kind of skill.
A2A is the request/result protocol, the SDK is the Python library, and the CLI
is a separate tool for project and delivery operations.

Before coding, write down the caller, one valid input, required result, one bad
input and the allowed side effects. Decide how the caller will retrieve the same
result and what counts as failure.

| Task | Smallest appropriate implementation | Additional preparation |
|---|---|---|
| Apply explicit rules or calculate a result | Python functions and conditions | No model needed unless the task also needs language interpretation |
| Extract or draft from natural language | A model call with a defined output contract | Approved model, supported route and caller access |
| Answer from a designated document | Retrieval, source checks and optionally a model | Indexed collection and access to its actual passages |
| Use a business system | One discovered tool operation | Connection, account consent, record access and applicable approval |
| Delegate a separate task | Another accessible Agent | Target installation or endpoint, input contract and result/continuation path |
| Keep information for later work | Deliberately scoped Memory | Read/write/delete rights, intended lifetime and verified recall |

The [concept guide](concepts.md) distinguishes releases, installations, runs and
tasks. If visual blocks fit the task better, use [Studio](studio-first-workflow.md)
instead; installing the Python SDK is not required for a Studio-only workflow.

## Prepare the project

### Check the environment first

Follow [setup and compatibility](setup-and-compatibility.md). Deployment from a
workstation is supported by this guide on macOS. Use Python 3.12 or later and an
isolated environment. Keep the SDK, CLI and platform versions separate and check
their compatibility before version-sensitive work.

From the skill root, the bundled examples can use a new environment:

```sh
python3 -m venv .example-venv
.example-venv/bin/python -m pip install 'novaos-agent-sdk==2.1.0' 'fastapi==0.162.6' 'uvicorn==0.54.0'
```

If that environment already contains your work, choose another project directory
or follow its maintenance procedure. Do not overwrite it merely to reproduce a
sample. The public distribution is `novaos-agent-sdk`; Python imports use
`novaos_client_sdk`.

### Choose a starting route

**Local example without the CLI:** use [example_agent.py](example_agent.py) and
[example_client.py](example_client.py) directly. Keep their dependencies and
expected greeting together. This route needs no Publisher or hosted installation.

**CLI project:** once a compatible CLI is prepared, inspect `novaos-cli version`
and `novaos-cli init --help`, then create a new project:

```sh
novaos-cli init --name example-agent --publisher "PUBLISHER_SLUG" --lang python
```

`PUBLISHER_SLUG` is a placeholder, not a publishing identity supplied by this
package. Obtain the authorized Publisher before hosted publication. A locally
created directory does not establish Publisher association or permission; use
[the publication prerequisites](deployment-workflow.md) and ask the Publisher owner to confirm your association and permission to submit.

Inspect the generated server, dependencies, manifest and runtime entrypoint.
Confirm Agent name, release version, `protocol: "A2A"` and skill IDs. Preserve
other required fields from the schema for that CLI version. Do not paste a small
manifest fragment over the complete generated file.

## Understand a complete Agent

This is the complete bundled greeting server. It requires the SDK and ASGI
server dependencies above, but no model or remote business service.

```python
"""Manual-derived greeting Agent. Start with the documented ASGI command."""
from fastapi import FastAPI
from novaos_client_sdk import A2A_JSONRPC_PATH, AgentBuilder, SkillResult

agent = AgentBuilder(name="tutorial-greeting", version="0.1.0")


@agent.skill("greet", description="Greet a person by name")
async def greet(ctx, input_text: str) -> SkillResult:
    name = input_text.strip()
    if not name:
        return SkillResult(output="Provide a name.", status="FAILED")
    return SkillResult(output=f"Hello, {name}!")


app = FastAPI()
app.post(A2A_JSONRPC_PATH)(agent.asgi_endpoint())


@app.get("/health")
async def health():
    return {"status": "ok", "agent": "tutorial-greeting", "version": "0.1.0"}
```

| Part | Its responsibility |
|---|---|
| `AgentBuilder` | Agent identity and registered operations |
| `@agent.skill(...)` | A named operation the caller can select |
| `ctx` | SDK-provided execution context; hosted identity and services require their real runtime setup |
| `input_text` | Incoming text; structured JSON needs explicit parsing and validation |
| `SkillResult` | Useful output, execution state, optional error and structured metadata |
| `FastAPI` / ASGI | The application served by the web server |
| `A2A_JSONRPC_PATH` | The matching SDK's A2A route; mount the SDK endpoint here |
| `/health` | Basic server identity and reachability; it does not execute the skill |

A separately supplied `id=` in `@agent.skill` is the operation selector used by
the caller. Do not assume a display name or a skill from another Agent is valid.
The Agent's release version is also distinct from the installed SDK version.

## Define input, output and failure

The greeting takes text and returns text. For a JSON request, document required
fields, their types, allowed ranges, unknown-field behavior and the expected
response fields. Declare matching input/output modes when needed, and keep the
manifest, handler and caller consistent.

| Outcome | What it means | What the caller must inspect |
|---|---|---|
| Completed execution | The operation finished | The business decision and useful output can still be negative |
| Rejected input or skill | The request cannot be accepted as supplied | Correct the selector, required fields or types |
| Failed execution | Processing did not produce the required result | The redacted error and first failing dependency |
| Input required | The task needs a person's reply | The same task/context and the requested next action |
| Authentication required | A real sign-in or credential prerequisite is missing | The supported authorization flow, not an arbitrary confirmation reply |
| Cancelled task | Work was cancelled through its supported lifecycle | Saved final state and any effects already performed |

`SkillResult.output` supplies the useful response. `metadata` can hold structured
facts alongside human-readable text. `status` is execution state, and `error`
explains a failure; do not use a successful transport response as the business
result. Only return information the caller is allowed to receive.

The [policy Agent](example_policy_agent.py) demonstrates the distinction. A
30-day request completes its assessment with `outside_policy`; malformed JSON
is rejected. Every result says that no reservation was created. It does not
check inventory or perform a booking.

## Run, call and retrieve

Supply `EXAMPLE_HOST`, `EXAMPLE_PORT` and the matching `AGENT_URL` for an unused
local-only listener. No actual address is embedded here. These unauthenticated
learning servers must not be exposed as public hosted services.

From the skill root, start the greeting server in one terminal:

```sh
.example-venv/bin/python -m uvicorn example_agent:app --app-dir references --host "$EXAMPLE_HOST" --port "$EXAMPLE_PORT"
```

Keep that terminal open. In a second terminal, in the same directory:

```sh
.example-venv/bin/python references/example_client.py --url "$AGENT_URL" --skill greet --input Nova
.example-venv/bin/python references/example_client.py --url "$AGENT_URL" --skill greet --input Cedar
.example-venv/bin/python references/example_client.py --url "$AGENT_URL" --skill greet --input ''
.example-venv/bin/python references/example_client.py --url "$AGENT_URL" --skill missing --input Nova
.example-venv/bin/python references/example_client.py --url "$AGENT_URL" --skill greet --input Nova
```

Expect the two different greetings, a failed blank input, a rejected unknown
skill, and a successful corrected call. The supplied client exits with 2 for a
non-completed task. It opens a new SDK client and reads the original Task ID
before printing the saved response.

For your own caller, the essential sequence is:

```python
from novaos_client_sdk import Client, Task, TaskState

async def read_greeting(agent_url):
    async with Client(base_url=agent_url) as client:
        task = await client.send_message("Nova", skill_id="greet")
        if not isinstance(task, Task):
            raise RuntimeError("Expected an A2A task.")
        if task.status.state != TaskState.COMPLETED:
            raise RuntimeError("The greeting did not complete.")
    async with Client(base_url=agent_url) as reader:
        saved = await reader.get_task(task.id)
        if saved.id != task.id or not saved.artifacts:
            raise RuntimeError("The expected saved result is unavailable.")
        return saved.artifacts[0].text
```

Read the actual artifact shape; another Agent may return structured data rather
than text in its first artifact. A Task ID is not a hosted Run ID or installation
Instance ID. [Interfaces and results](interfaces-and-results.md) explains the
calling surfaces, files and persistence checks. Stop your owned server when done.

## Validate structured data

The policy example parses JSON, checks that it is an object, validates nonempty
book-title strings and rejects boolean or string day counts. Python's `bool` is
an `int` subclass, so a business integer check must deliberately exclude it.
A list entry counts even if its title duplicates another entry.

For schema validation, install the matching SDK's `schema` extra in the same
active project environment:

```sh
.example-venv/bin/python -m pip install 'novaos-agent-sdk[schema]==2.1.0'
```

Without that extra, importing the validation helper can succeed but calling it
fails because its schema dependency is missing. Restart the owned example
server after changing dependencies. The following fragment belongs before
endpoint setup in an existing Agent server:

```python
import json
from novaos_client_sdk.schema_validation import validate_against_schema

@agent.skill("check-owner", description="Validate an action owner")
async def check_owner(ctx, input_text):
    try:
        value = json.loads(input_text)
    except json.JSONDecodeError:
        return SkillResult(output=None, status="REJECTED", error="Provide a JSON object.")
    schema = {
        "type": "object",
        "properties": {"owner": {"type": "string"}},
        "required": ["owner"],
        "additionalProperties": False,
    }
    if validate_against_schema(value, schema):
        return SkillResult(output=None, status="REJECTED", error="owner must be a string.")
    return SkillResult(output=json.dumps(value))
```

Check a string owner, a numeric owner, missing `owner`, an extra field and invalid
JSON. Correct the bad request and submit it again. Schema validity does not prove
that a real person exists or has authorization. Add domain rules explicitly;
do not silently invent an owner or convert an unknown value to make it pass.

## Compose work and add capabilities

Use normal Python functions for reusable logic, conditions for explicit routing
and bounded loops for repetition. Use asynchronous calls for independent work,
with limits appropriate to the service. A prerequisite-dependent step must wait
for its input. Keep one logical operation's identity stable when retries could
otherwise repeat a write.

| Studio concept | Python implementation |
|---|---|
| Start, Function, Response | Handler arguments, ordinary functions and `SkillResult` |
| Condition / Router | Explicit conditions; use a model only when interpretation requires it |
| Parallel / Loop | Controlled asynchronous calls or bounded loops |
| Agent block | Approved model call or a separately callable Agent, as the task requires |
| Knowledge / Memory | Retrieval or Memory client with its resource and lifetime checks |
| API / File / MCP Tool | The corresponding configured SDK binding or discovered operation |
| Human input | A saved task pause, authorized response and continuation |

For models, collections, graph retrieval and Memory, read
[the full resource chapter](knowledge-and-models.md). For tool selection, schemas,
file/HTTP/notification operations and child Agents, read
[tools and human decisions](tools-and-approval.md). The [tool helpers](example_tool_helpers.py)
are optional fragments, not automatically enabled capabilities.

A local Python import does not create a platform service. A tool catalog entry,
organization authorization, saved connection, personal consent and runtime caller
grant are separate conditions. Test the smallest permitted read before embedding
it in a larger task. Declare each dependency and keep errors visible.

## Follow a longer task

Retain the Task ID returned by the original request. Use `get_task` for status;
use streaming or subscriptions only when the endpoint supports them. A closed
connection is not a final result. Keep the returned ID even if a timeout occurs.

For a task waiting for a person's input, continue the same task and context.
For cancellation, request it only on an active or waiting task, then read the
saved cancelled state. Cancellation does not promise to undo an earlier effect.
The full [task lifecycle procedure](interfaces-and-results.md#stream-continue-and-cancel-a-task)
contains code for streaming, requester confirmation and cancellation.

Requester input, native hosted approval and external account authorization are
separate interactions. A word such as “confirm” does not grant tool access or
implement an organization approval service. Use
[the approval lifecycle](approval-decision-and-continuation.md) before a protected
hosted operation. Verify restart recovery separately if it is a requirement;
the sample's default in-memory task store does not survive a server restart.

## Evaluate known examples

Define the input and expected result before running an evaluation. With the
bundled greeting server running, save a new suite file such as `greeting-eval.json`:

```json
{
  "name": "tutorial-greeting",
  "description": "Known outputs for the bundled greeting skill",
  "cases": [
    {"case_key": "greet-nova", "input": "Nova", "expected_output": "Hello, Nova!", "rubrics": ["exact_match"]},
    {"case_key": "greet-cedar", "input": "Cedar", "expected_output": "Hello, Cedar!", "rubrics": ["exact_match"]}
  ]
}
```

Use a new output filename so an earlier result is preserved:

```sh
novaos-cli eval local --suite greeting-eval.json --agent-url "$AGENT_URL" --output greeting-eval-result.json --json
```

For this two-case positive suite expect both cases to pass and `allPassed: true`.
Put an intentionally wrong expected answer in a separate negative-control suite;
it should fail and return a nonzero exit status. Inspect the saved result file.
The CLI evaluation result is not a substitute for the actual task artifacts, so
also retain the SDK caller's independent result readback.

Use boundary and failure cases as well as happy paths: changed input, malformed
input, missing required fields, wrong skill, resource denial, a source that cannot
answer and a corrected retry. Model outputs need meaning/source checks, not only
exact text matching. See [evaluation](evaluation.md).

## Prepare a hosted release

A successful local run is one prerequisite, not an installed NovaOS Agent.
Follow [deployment](deployment-workflow.md) for the actual delivery workflow.
Before submission, check the complete manifest with:

```sh
novaos-cli manifest validate manifest.json
```

Verify these together:

- Agent name and release version match the code, package and intended submission.
- The selected skill IDs and supported input/output contract match the handler.
- The entrypoint mounts the A2A endpoint and the image includes its dependencies.
- The manifest retains required runtime, resource and network declarations.
- Ordinary configuration fields, required Secrets and policy settings are distinct.
- The intended Publisher, review route and consuming user or Service Account are prepared.

Merge permission/secret fragments into the existing manifest; never replace its
whole permission object and drop unrelated requirements. A required Secret can
be requested at installation even if the caller plans to use a different skill
in the same Agent. Use a separate release when a genuinely key-free installation
is required. [Installation configuration](installation-configuration.md) explains
field ownership and saved readback.

Publish a version, complete applicable review, locate the catalog Agent and
install that version for the intended caller. Record the installation identity.
Then run the actual user or application path and reopen the same result. A
backend Service Account test does not replace the human's application journey.

## Troubleshoot the first failing boundary

| Observation | Check before changing code |
|---|---|
| Import/module error | Active environment, distribution name, Python version and required extras |
| CLI missing or A2A rejected | Compatible CLI installation and manifest schema; do not switch to a legacy protocol |
| Connection refused | The owned server is running and the caller uses its assigned listener |
| Health works but a call fails | A2A mount, actual registered skill ID and request shape |
| JSON or schema rejection | Required fields, types and business constraints; retain the rejected example |
| A completed task has the wrong result | Actual artifact, domain decision and source; status alone is insufficient |
| Model/tool unavailable | Runtime context, resource declaration, actual caller grants and selected resource |
| Task missing after restart | Task-store lifetime; do not claim persistence from an earlier same-process read |
| Stream ends or a write times out | Existing task/run and destination readback before another submission |
| Local example works but hosted run fails | Installed version, configuration, Secrets, caller and resource access |

Keep the input, expected result, redacted failure and the correct task/run reference.
Do not put credentials in prompts or support messages. Use
[verification and recovery](verification-and-recovery.md) for the next action.

## Finish with a delivery record

Record the source/release, dependency versions, target, caller, required resources,
valid input, expected output, failure cases and retrieval procedure. Keep the
original failure and the corrected result as separate attempts. State what was
actually tested: local behavior, hosted execution, external effects and restart
recovery are different checks.

A useful first delivery has one working task, one meaningful negative case and
a repeatable saved-result check. Give the recipient the entry, access route,
sample, expected result and support path using [Deliver and verify an Agent](journey-deliver-and-use.md).
This chapter is based on the user manual's current A2A learning path; check current
public SDK and CLI guidance before adapting it to another release.
