# Diagnose a run and restore service

Keep the caller, organization, Agent version, approximate time and the full Run or Workflow identifier with the issue. Use the same small input for a safe retest, and remove credentials and unrelated private information from support material.

## Find the first useful failure

1. Open the calling Service Account's **Runs** view and identify the matching request, status and time.
2. Where authorized, inspect Agent execution logs for the same Agent and time. Some messages may lack a Run ID; correlate carefully instead of assuming a match.
3. Ask an authorized platform reviewer to inspect the matching workflow's timeline and actual result. A workflow marked completed can contain a handled failure.
4. Review the relevant audit event for administrative actions. Audit, execution logs, account runs and workflow results answer different questions.
5. Correct the identified input, access or dependency and, when safe, retry. Reopen the new result and compare its actual output with the expectation.

## Common recovery paths

- **Model denied:** confirm the exact alias, organization and caller permissions. A picker entry is not runtime authorization.
- **Knowledge missing:** check processing, chunks, library, query and filters before changing the answer prompt.
- **Tool fails:** inspect the nested result, connection, account and required arguments. After an uncertain write, inspect the destination first.
- **Published Chat differs from the editor:** verify its live version, access mode and selected output, then test through the consumer entry.
- **Human review appears stalled:** inspect the actual pending request and supported continuation, then verify the resumed result. A publication approval queue is a separate process.

For an uncertain submission, preserve the same body and idempotency key where the route supports that contract. A corrected terminal failure is a new logical request. Retain both outcomes. Provide support the affected surface, time zone, relevant identifiers, expected and actual result and a redacted error.
