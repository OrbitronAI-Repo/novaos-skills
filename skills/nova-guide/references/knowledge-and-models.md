# Build with models, document knowledge and memory

Use this chapter when a task needs a model response, source material or information
retained beyond one calculation. These are separate resources with separate
configuration, permissions and verification. A deterministic greeting or policy
check needs none of them.

## Choose the resource by the question

| Need | Resource | What proves the result |
|---|---|---|
| Interpret a note or draft a response | Chat model | The actual answer meets the task's requirements |
| Produce a numeric embedding | Embedding model | A usable vector from the intended model, then a meaningful retrieval check |
| Retrieve facts in approved documents | Knowledge | Correct passages from the intended indexed collection |
| Explore relationships across documents | GraphRAG, where provided | Relationships and answer claims checked against original documents |
| Keep a fact for later work | Memory | Correct scope, committed storage and later independent recall |
| Keep a file for download | File storage | Downloaded content matches the uploaded object |

File upload does not automatically index Knowledge. Retrieval does not by itself
write a supported answer. A response in the same conversation does not prove
persistent Memory. Pick the smallest set the task actually uses.

## Prepare the real execution context

The SDK examples need the services configured for the Agent. A local greeting
server and an installed Python extra do not supply model, Knowledge or Memory
access. The hosted runtime supplies the appropriate service connections and
execution context; keep service addresses and tokens out of reusable source.

For a backend Service Account, check four layers: the Agent's declarations,
administrator-granted capabilities, scopes requested by the backend and scopes
actually issued. Also check access to the specific resource. A successful token
request or a role name alone proves none of the other layers.

Use `ctx.to_execution_context()` for clients that accept an execution context.
Where an A2A Agent needs the supplied user context, add the matching
`UserContextExtension` during Agent construction and verify that it is delivered
by the selected caller. Do not copy a browser token to simulate that context.

For the pinned example environment, install only the extras you need, such as
`novaos-agent-sdk[llm,crypto]==2.1.0`. Use the matching SDK documentation when
changing versions.

## Choose the model request path before choosing credentials

| Topic | NovaOS LLM Gateway | Direct provider integration |
|---|---|---|
| Request | Agent calls the configured Gateway | Agent calls its permitted provider endpoint |
| Client | SDK `LLMClient` with execution context | The provider's supported client |
| Provider key | Kept behind the Gateway | Delivered through the Agent's declared protected Secret |
| Model selection | An available, permitted Gateway model ID | Model and endpoint supported by that provider integration |
| Billing and limits | Gateway configuration, with actual enforcement checked | Provider billing and provider-side limits |

A customer-supplied key configured behind the Gateway remains the Gateway path.
The phrase BYOK describes key ownership, not which route the request takes.
A provider key, an execution token and a backend Service Account credential have
different purposes and cannot replace one another.

### Call an available Gateway model

Have the author declare model use, the administrator permit the selected model
and the backend request the granted model scope where required. A model scope
is specific to the selected model. A broader scope is used only when already
authorized; requesting it does not assign a grant.

The manifest fragment `{"permissions":{"tools":["llm"]}}` declares a dependency.
Merge it with existing tool/network permissions. Do not discard `memory` or other
entries that the Agent still needs. Publish the changed release and verify the
caller's installation actually uses it.

Add the following fragment to an existing Agent server, before its A2A endpoint
is mounted. `NOVAOS_MODEL` is a configuration name in this example, not a universal
field that every Agent automatically reads.

```python
import os
from novaos_client_sdk.llm import LLMClient

@agent.skill("find-owner", description="Find an action owner in a short note")
async def find_owner(ctx, input_text):
    async with LLMClient(execution_context=ctx.to_execution_context()) as llm:
        model = os.environ["NOVAOS_MODEL"]
        if model not in await llm.available_models():
            return SkillResult(output=None, status="FAILED", error="Choose an available chat model.")
        answer = await llm.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "Return only the action owner's name. If no owner is stated, return Not provided."},
                {"role": "user", "content": input_text},
            ],
        )
        return SkillResult(output=answer.choices[0].message.content)
```

Test a note naming an owner and a note with no owner. Inspect the returned and
saved answer, rather than trusting a model-availability list. For embeddings,
use `llm.embeddings.create(model=..., input=...)` with an enabled embedding model;
a chat-only model is not an embedding model.

If a model is unavailable or reports a model-access error, check the exact ID,
installation version, effective grant, requested scope and issued scope. The
error code alone does not identify which layer is wrong. A missing execution
context is not repaired by changing the prompt.

### Deliver a direct-provider Secret deliberately

A direct-provider Agent must declare the required Secret name and permitted
outbound destination, include the provider client dependency, and implement that
specific provider's request contract. The installer supplies the Secret through
the protected installation control. Ordinary configuration is not a secret store.

Use `ctx.get_secret` and the delivery mechanism documented for that SDK/runtime;
verify protected delivery in the actual installation. Return a clear
`AUTH_REQUIRED` or failure result when the required key is absent. Do not print
the key, include it in a prompt, or silently fall back to a platform-paid model.

Check the exact endpoint, model, key permissions and provider limits separately.
A key change alone does not change the endpoint or model. If one multi-skill
release requires a provider Secret, installation can request it even when the
user wants only another skill. Use a release whose declared requirements match
the intended installation. See [installation configuration](installation-configuration.md).

## Retrieve a fact from a selected collection

Prepare an approved collection and verify that the execution identity can read
it. Studio knowledge selection and SDK collection access are separate checks.
Set the example's `NOVAOS_COLLECTION` only from the intended resource record.

Use a small fictional source with two known facts: a fourteen-day borrowing
period and the reference code cedar-sample. Confirm processing before querying.
This fragment returns retrieved material; it does not generate a written answer.

```python
import json
import os

@agent.skill("search-library", description="Retrieve a tutorial library fact")
async def search_library(ctx, input_text):
    result = await ctx.tools.knowledge.search(
        input_text, limit=3, collection=os.environ["NOVAOS_COLLECTION"]
    )
    error = isinstance(result.data, dict) and result.data.get("isError", False)
    if not result.success or error:
        return SkillResult(output=None, status="FAILED", error="Knowledge search failed.")
    return SkillResult(output=json.dumps(result.data))
```

Ask the borrowing question, the reference-code question and a paraphrase. Inspect
passages, source identity and the actual values. An empty result can mean wrong
collection, incomplete indexing or an unsuitable query; it does not immediately
prove the fact is absent. An access denial requires a resource correction.

### Ingest and verify documents

1. Select an approved source and record a known phrase. If parsing is separate,
   check extracted text before requesting indexing. OCR needs comparison with
   the image, especially numbers and units.
2. Use the supported ingestion route. In the SDK route, `knowledge.ingest`
   returns a job to follow with `poll_until_complete`; supply the metadata that
   the selected collection requires. Batch ingestion uses `IngestItem` and
   `poll_batch_until_complete` where supported by the matching SDK.
3. Keep each job/document reference. Submission is not completion. Inspect
   every terminal result in a batch rather than declaring the batch successful
   from its accepted response.
4. Treat `failed`, `cancelled` and any other terminal non-success state as a failure. Correct
   the source or parser before a deliberate new attempt. Changing a filename's
   extension does not convert its contents.
5. After successful indexing, inspect the document, chunks and enabled state
   available on that route. Retrieve the known phrase from the intended
   collection and compare it with the source.

The optional RAG ingestion API and Studio upload are different routes. Confirm
formats, batch limits and pagination for the one you use. The manual's API
example batches at most 100 documents; verify the deployed limit before batching.
If status polling is throttled, keep checking the existing jobs with the
supported backoff. Re-uploading the same batch is not polling recovery.

### Turn passages into a supported answer

Bind the query to the current question, retain passage provenance and constrain
the answer to the approved source scope. Check each material claim against its
quoted source. A valid citation to an unrelated passage is insufficient.
Ask a question that the documents cannot answer and inspect the documented
refusal or review path. Do not invent the missing fact.

After adding a second source, ask a question about a fact unique to it and verify that its filename and quotation support the answer. Repeat a question about the original source; adding a document does not require every answer to switch citations. After deleting one owned practice source, verify that it is
absent from listing and target-filtered search, then ask both the deleted-source
question and a retained-neighbor question. The neighbor should still work.
Do not delete an entire shared collection to test one document. Re-ingestion
can create a new document ID; deletion does not promise instant physical erasure
of every derivative artifact.

Use [knowledge validation](knowledge-ingestion-and-answer-validation.md) for
focused troubleshooting and [the Studio example](examples.md) for an actual
source-aware JSON graph.

### Practice with a source-limited policy

The source manual describes a fictional `grounded-policy` exercise and includes its source files. The complete project is not bundled in this skill; obtain the current manual source files and keep the SDK pin and files together. Prepare the supplied policy in an accessible indexed Knowledge collection, verify that a search returns its text and document/chunk identifiers, and configure the same collection and approved model for the intended installation. The example declares Knowledge and model capabilities and uses the platform execution context; obtain the matching registered retrieval dependency and effective caller grants for your deployment.

The caller asks four questions and reads each saved run with a fresh client. The first three check the borrowing period, a 30-day request and whether a policy check creates a reservation; compare the quoted source text and document/chunk identifiers with an independent search. The late-fee question should return `no_evidence`, because this fixture contains no fee rule. The model selects excerpt identifiers, while the returned quotations and identifiers come from retrieval; still review whether selected excerpts fully answer the question.

This small exercise cannot establish inventory availability or personal eligibility. Its fixed-word guard may also decline an otherwise answerable question, and a matching quotation can answer only part of a question. A blank input, missing configuration or denied resource should fail without an accepted answer. Investigate the saved run, configuration, effective grants and model access before retrying; a polling timeout alone does not prove platform failure.

The example first searches for the known policy reference to identify the
intended document, then restricts question results to that document. It rejects
retrieval errors, degraded responses, malformed or duplicate source references,
and unsupported model output rather than treating them as evidence. The model
selects existing excerpt IDs; the application constructs quotations from the
retrieved text and checks those IDs. Independently compare each quotation and
source reference with retrieval, and review whether all material parts of the
question are answered. A syntactically valid citation alone cannot prove that.

## Use GraphRAG only where it is configured

GraphRAG builds entities and relationships from documents. Ordinary passage
retrieval finds a stated fact; graph questions explore connections across
records. Confirm the graph tools, model access, query configuration and collection
with the resource owner before relying on this route.

Prepare a small fictional set with explicit links, ingest every source, request
the supported graph build and inspect completion separately. Ingestion alone
does not build a graph. Check the expected entities, relationship directions
and original passages; model-driven extraction counts can vary.

Ask one specific relationship question, one broader collection question and one
question outside the source material. Check that qualifiers, event order and
negative statements survive in the answer. A generated summary may not be an
original source. “Not found” in a generated answer does not prove absence from
the underlying documents. Refresh the graph after source changes and repeat
the affected checks. Graph completion is not an accuracy or business-approval
result.

## Select Memory scope, permissions and lifetime

| Scope or operation | Intended use | Required verification |
|---|---|---|
| `run` | Scratch information within one execution | Same-run identity, permitted operations and configured expiry |
| `task` | Information tied to a workflow task | Matching task identity and its lifetime |
| `agent` | Recall across conversations with the same Agent | Commitment, stored ID and fresh-conversation readback |
| `hint` | Suggest a user observation | Acceptance is not proof of promotion into user memory |
| `user` / `tenant` | Broader records governed by caller policy | Supported delegation and capabilities; never infer permission from a scope string |

For the direct client, use `async with ctx.memory.client() as memory:` inside the
configured Agent. A lower-level client uses headers from the execution context;
`ctx.to_auth_headers()` is not an AgentExecutionContext method. Match this to
the SDK release, especially for long-running clients.

Declare Memory use without dropping other permissions. Reading, writing and
cleanup are separate grants; request each one your agent needs and no more.
Prepare all required operations before a test write. A Service Account scope
request does not create a supported user-delegation path or permit broader
user/organization writes.

### Verify a complete Memory lifecycle

1. Choose a unique synthetic marker and the intended scope. Keep the original
   marker and write receipt. Use a stable idempotency key for retries of one
   logical write, and a different key for another exercise.
2. Write through the authorized client. For a persistent Agent write, a proposal
   receipt can represent a pending change rather than committed storage.
3. Where proposal status is supported, follow it with a bounded wait and require
   committed status plus the stored record ID. A missing proposal endpoint or
   timeout remains unresolved. Do not pass a proposal ID to `forget`.
4. Query the exact marker. Require the expected content and identity in a
   non-partial result. For persistent scope, repeat from a new conversation
   with the same Agent, organization and authorized caller. Same-conversation
   history is not that test.
5. Delete only the owned stored record with `forget(scope=..., memory_id=...)`.
   Confirm the deletion count, then make a fresh non-partial query and verify
   the exact record/content is absent.

For an initialized client, the core operations are:

```python
written = await memory.write(scope="run", content=marker, tags=["tutorial"], ctx=ctx)
found = await memory.query(scope="run", query=marker, top_k=10)
# Verify exact content and stored ID; reject partial results before relying on them.
removed = await memory.forget(scope="run", memory_id=written.memory_id,
                              reason="Remove the owned tutorial record")
after = await memory.query(scope="run", query=marker, top_k=10)
```

This is a lifecycle fragment, not a complete cleanup handler. If a call fails
after writing, retain the stored/proposal reference and resolve that owned
record. Do not generate repeated test writes while cleanup is unresolved.

`memory.hint(..., ctx=ctx)` is a suggestion. `assemble_context(..., ctx=ctx)` can
report `partial` and `sources_skipped`; inspect both before treating assembled
context as complete. Content recall and correlation from a proposal to its
committed record are separate requirements.

### Keep expiry, clearing and suppression distinct

Deleting one record, automatic expiry, clearing existing records while allowing
new writes, and erasing while suppressing future writes have different effects.
Do not use a broad erase operation as a routine tutorial reset. Check the exact
contract and permissions before any such action. A successful deletion response
does not prove that the same caller can write again.

In SDK 2.1.0, `MemoryClient.write` accepts the optional `ttl_seconds` argument. The deployment determines permitted scopes, values and retention behavior; confirm them before relying on expiry.

Use the deployment's supported retention settings; expiry-time visibility and
later physical/index cleanup can be different. Memory deletion does not remove
all conversations or an account. Avoid promises about retention, re-enablement
or erasure based on a result from another deployment.

## Diagnose the missing layer

| Symptom | Next check |
|---|---|
| Model unavailable or denied | Exact model, installed declaration, actual execution context and issued scope |
| Search accepted but no passage | Selected collection, processing, enabled document and exact known phrase |
| A written answer cites the wrong file | Per-passage provenance and response field mapping |
| Graph answer adds a relationship | Original records, extraction and generated-summary provenance |
| Memory write/read succeeds but cleanup fails | Matching delete permission and the owned stored ID |
| Agent fact absent in another conversation | Scope, commitment, identity consistency and non-partial query |
| Proposal status missing | Supported status route; do not invent commitment |
| Hint accepted with no user fact | Later promotion result; acceptance alone is insufficient |
| Tool connection fails but direct client works | Verify the required route separately; do not use the other route to bypass a denial |

Record the failing boundary and next permitted action. Keep protected values out
of prompts and reusable examples. Return to [building an Agent](build-an-agent.md)
or [evaluation](evaluation.md) after the resource checks are complete.
