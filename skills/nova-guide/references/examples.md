# Use the bundled workflow, Agent and tool examples

Choose one example below. The Studio file uses the manual's native export shape;
the Python examples use the SDK 2.x / A2A interface. Each starts with fictional
data. No account, organization, workstation address or credential is supplied.

| Goal | Files | Needs |
|---|---|---|
| Import a grounded-answer workflow | [Workflow JSON](studio-library-workflow.json), [fictional source](studio-library-source.md) | Studio access, an enabled model and a searchable Knowledge collection |
| Build a greeting Agent | [Greeting server](example_agent.py), [manifest](example_agent.manifest.json), [caller](example_client.py) | Python 3.12+, compatible SDK, FastAPI and Uvicorn |
| Return a structured policy decision | [Policy server](example_policy_agent.py), [manifest](example_policy_agent.manifest.json), [caller](example_client.py) | Same Python environment; no model or platform account for local practice |
| Reuse a tool pattern | [Tool helpers](example_tool_helpers.py) | A hosted execution context and each tool's authorized service |
| Check a workflow graph before importing | [Graph checker](../scripts/check_workflow.py) | Python 3, standard library only |

## Studio: import the real workflow shape

The JSON has an outer `version` and `state`. Inside `state`, `blocks` holds the
nodes, `edges` connects their identifiers, `subBlocks` holds configured fields,
and `outputs` describes results. This is a native export example, not a formal
schema covering every Studio release. Preserve the envelope for native JSON
Import. Use the supported native import for this exercise.

The graph contains ten blocks and nine edges:

```text
Start -> Check Question -> Valid Question
                            | yes -> Search Library -> Draft Answer
                            |                          -> Check Citation
                            |                          -> Supported Answer
                            |                             | yes -> Answer
                            |                             | no  -> Needs Review
                            | no  -> Fix Input
```

1. Start with the [Studio prerequisites](studio-first-workflow.md). You do not
   need the Python SDK for this route. Upload the fictional Markdown source to
   an approved tutorial collection and verify that processing and retrieval work.
2. From the skill root, optionally run the read-only graph check:
   `python3 scripts/check_workflow.py references/studio-library-workflow.json`.
   Expect `valid: true`, `blocks: 10`, `edges: 9`. This checks graph identifiers,
   not Studio compatibility, model availability or execution.
3. Choose **Workflows → JSON Import** and select the JSON. Give the imported copy
   a distinct name. Reopen it and compare the ten block names and nine edges.
4. In **Search Library**, select your collection, keep Search and three results.
   In **Draft Answer**, choose your enabled model and supply a protected saved
   credential only if its mode requires one. Both resource selections are empty
   in the distributed file. Keep conversation memory off for this exercise.
5. In Start, enter `How long can I borrow a book?`. Run and inspect Search Library,
   Check Citation and Answer. The answer and quotation must contain the source's
   sentence about 14 days; the source must name the document actually retrieved.
6. Run the reference-code question, a parking-fee question and blank input
   separately. Expect the fictional code, `needs_review` without an invented
   price, and `invalid_input` respectively. A corrected question needs a new run.
7. Reopen each saved result. If you later add a document, verify that `source`
   follows the matching passage instead of retaining a fixed filename.

The citation function checks that the quotation occurs in a retrieved passage.
It does not prove relevance or resolve conflicting sources. If multiple retrieved
documents contain the same quotation, the example selects the first matching
passage; that order does not establish which source is authoritative. Compare the
source and its context before using the answer. Needs Review returns
text; it does not create a ticket, notify a reviewer or pause for approval.
If import fails, preserve the error and original file, compare the format with
an export from your Studio version, and stop before replacing an existing flow.
Publish and verify the deployed consumer experience as a separate step.

## Each Python Agent includes its manifest

The greeting and policy examples each include a manifest. `protocol` is `A2A`; `agent_module` identifies the `agent` object, while the Uvicorn command runs the separate `app` object. The declared skill must match the handler and caller. See [manifest fields](developer-journey/manifest-guide.md).

The Publisher and base-image placeholders are intentional unresolved **deployment** values. They are unnecessary for a local-only exercise, and must be replaced with authorized, version-compatible values before official validation or publication. The local server does not read the manifest. A local trial therefore checks the file and code separately; it does not prove the manifest can be published.

Copy the selected server, its manifest and caller into a **new project outside this instruction package**. Keep the source package intact so integrity and future updates remain usable. From the package directory, after choosing `AGENT_PROJECT` as a new external directory:

```sh
if mkdir "$AGENT_PROJECT"; then
  cp references/example_agent.py "$AGENT_PROJECT/example_agent.py"
  cp references/example_agent.manifest.json "$AGENT_PROJECT/manifest.json"
  cp references/example_client.py "$AGENT_PROJECT/example_client.py"
else
  printf '%s\n' 'Project directory was not created; choose a new location before copying.' >&2
fi
```

If `mkdir` fails because the destination exists, stop and choose a new directory or inspect the existing project before any copy. For the policy example, use its `example_policy_agent.py` and `example_policy_agent.manifest.json` instead. Do not overwrite an existing project.

From the package directory, check the selected local project before executing it:

```sh
python3 scripts/check_agent_project.py --project "$AGENT_PROJECT" --stage local-trial --manifest "$AGENT_PROJECT/manifest.json" --source "$AGENT_PROJECT/example_agent.py" --output "$AGENT_PROJECT/check-local.json"
```

Use the policy source path for that example. Choose a new report filename for each attempt. Review every finding. The helper never imports or runs the project and cannot prove that an A2A implementation behaves correctly; execute the trial and read back the saved result below.

## Python: prepare an isolated local example

Follow [preflight and installation](setup-and-compatibility.md) first. The
supported deployment-workstation scope is macOS. These examples can run without
NovaOS sign-in, a model key, Docker or a Publisher for local practice.

From the new project directory, create a separate environment; do not overwrite an existing
project environment. The following dependencies match the exercised example:

```sh
cd "$AGENT_PROJECT"
python3 -m venv .example-venv
.example-venv/bin/python -m pip install 'novaos-agent-sdk==2.1.0' 'fastapi==0.162.6' 'uvicorn==0.54.0'
```

Supply `EXAMPLE_HOST`, `EXAMPLE_PORT` and the matching `AGENT_URL` for an unused
local-only listener. These values are intentionally not embedded in the package.
Do not expose this unauthenticated tutorial as a public service. Keep the server
terminal open and use a second terminal in the same project directory for calls.

### Greeting and saved-task readback

```sh
.example-venv/bin/python -m uvicorn example_agent:app --host "$EXAMPLE_HOST" --port "$EXAMPLE_PORT"
```

In the second terminal:

```sh
.example-venv/bin/python example_client.py --url "$AGENT_URL" --skill greet --input Nova
```

Expect a completed task and `Hello, Nova!`. The client opens a new SDK client to
retrieve the same task and prints that saved response. Change the name to verify
that the result changes. Try an empty input: expect failed state and exit 2.
Try an unknown skill: expect rejection. Correct it to `greet` and repeat.
Task IDs belong to that server; this example does not configure restart-persistent
storage. Stop the owned server when finished.

### Structured borrowing-policy decisions

In the server terminal, start the policy server using another free listener or after stopping your first example server:

```sh
.example-venv/bin/python -m uvicorn example_policy_agent:app --host "$EXAMPLE_HOST" --port "$EXAMPLE_PORT"
```

Keep that server running. In a second terminal with the same prepared example environment and matching `AGENT_URL`, run:

```sh
.example-venv/bin/python example_client.py --url "$AGENT_URL" --skill check-policy --input '{"titles":["Cedar Atlas"],"days":7}'
```

Inspect both the human text and artifact data. A valid request returns
`within_policy`; `reservation_created` remains false. The fixed rules allow one
to three nonempty titles and one to fourteen integer days. Each list entry counts,
including duplicates. This is fictional policy, not inventory or booking logic.

| Input change | Expected decision and state |
|---|---|
| One title, one day; three titles, fourteen days | `within_policy`, completed |
| Thirty days or four titles | `outside_policy`, completed assessment |
| Invalid JSON, empty title list, blank title or boolean days | `invalid_input`, rejected |
| Corrected valid request after rejection | New completed task, `within_policy` |

Completed means the assessment finished; it does not mean the borrowing request
was accepted. Reopen the same task and compare its decision and metadata. For
hosted delivery, complete the bundled manifest, run the official validator, use your authorized Publisher and
follow [deployment](deployment-workflow.md); these source files do not publish
or install themselves.

## Reuse the tool helpers deliberately

`example_tool_helpers.py` provides three opt-in patterns:

- `discover_tools(ctx)` returns the caller's tool descriptors. Inspect exact
  names and input schemas before selecting an operation. It does not call them.
- `read_file(ctx, file_id)` downloads one known, authorized file and checks the
  typed result for failure. It does not upload or index a document.
- `calculate_total(ctx)` runs a fixed calculation through the configured code
  service. This is remote execution capability, not ordinary local Python.

Import only the needed helper beside a registered hosted skill. Call it with the
SDK-provided context, inspect its returned data according to the service contract,
and return the useful output through `SkillResult`. The helper does not provision
services, grant scopes, capture raw errors in user output or auto-retry writes.

A fixed calculation can still require execution approval under the deployed
policy. Keep that control in place. These live tool patterns require their own caller, resource and destination
verification. Syntax checks or a local fake context do not prove hosted service
access. See [tools and approval](tools-and-approval.md) and
[file/result checks](interfaces-and-results.md). The greeting and policy examples
are complete local servers; the tool helpers are integration fragments.

## Source and verification boundary

Adapted from the user manual's Local Quick Start, Build and Call an Agent,
Borrowing Policy, Tools and Other Agents, and Grounded Library Answers chapters.
The workflow preserves the manual example's structure with replacement sample
identifiers and empty resource selections. Dates, source-system links and private
provenance are outside this package. Use current official documentation when
adapting it to a different SDK or Studio release.

Local HTTP execution validates the Python examples separately from structural
and function checks on the Studio JSON. Live Studio import, model retrieval and
hosted tool calls require the receiving workspace and remain separate checks.
