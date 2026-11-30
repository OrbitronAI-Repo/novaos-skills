# Validate a knowledge-backed answer

Use this Studio exercise when an answer must be checked against a designated source. It describes a configured worked example, not a guarantee that every delivered Agent uses the same fields or review path. Obtain an approved or fictional source, an accessible Knowledge Base, working storage and embedding configuration, and an enabled model for the intended workspace and caller.

## Prepare and verify the source

1. Select the intended workspace and library. Upload a small supported document and wait for processing. Reopen its record and inspect the filename, processing state, enabled status and chunks.
2. Select that library in the workflow's Knowledge Search block and connect the current question through the reference picker. Search for a distinctive phrase from the source and inspect the returned passage before evaluating an answer.
3. If processing fails, retain the error. A valid replacement with a distinct name is a separate record, not proof the failed record was repaired. Wait for its processing and test retrieval. If a valid small source still fails, ask the administrator to inspect the processing service.

The *Knowledge and Connections* user-manual chapter says: “Upload success alone does not demonstrate retrieval or answer correctness.” Embedding configuration is separate from the answer-generation model; do not alter an existing library's embedding model or vector dimensions without its supported migration procedure.

## Test evidence, meaning and boundaries

1. Run a question answered by the source. In the current execution, inspect the returned answer, source and quotation supported by this workflow. Compare the claim and the exact passage with the original document, then reopen that saved result.
2. Ask the same question in different words in a separate run. The answer should preserve the source's meaning, not necessarily its wording. A quotation occurring in a document does not by itself prove it answers the question.
3. Ask for information absent from the source. In the manual's library example, its configured **Needs Review** branch requests further help; it does not create a ticket or send a message. For another delivered Agent, follow its own documented unsupported-answer route.
4. If testing multiple documents, check the filename against the actual retrieved passage for each question. A correct sentence with the wrong source is an incorrect result. The example's first matching passage does not decide which duplicate is authoritative.
5. After a source change, wait for processing, use the supported update or removal procedure so obsolete material does not remain silently available, and repeat the affected questions. Treat passage retrieval and graph-based answers as separate capabilities with separate setup and verification.

If retrieval is empty, check processing, selected library and the query before changing the prompt. Confirm model access and the intended execution identity if generation fails. See [Studio knowledge and connections](studio-knowledge-and-connections.md) and [models and documents](../references/knowledge-and-models.md).
