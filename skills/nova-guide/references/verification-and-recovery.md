# Check delivery and recover an incomplete request

Use this reference before handing an Agent to its intended user or application.
Choose the relevant checks for the agreed delivery and define the expected
result before running them.

| Delivery check | Expected useful observation |
|---|---|
| First access | An intended user signs in, selects the correct organization and opens an allowed function |
| Python behavior | Valid input returns the specified output; an invalid operation is rejected and correction succeeds |
| Hosted release | The intended version completes publication and installation, then runs through the required caller path |
| Knowledge | The document finishes indexing, retrieval finds its relevant passage and any generated answer is supported |
| Tool integration | The intended identity performs the permitted operation and the external effect is independently checked |
| Memory | The agreed write, later recall and authorized removal behave as required |
| Application handover | The end user's own application session displays the matching result and saved request |

## Reopen the same result

Keep the returned Run or Task ID with the original request. Retrieve that result
using its matching interface, caller and organization. Confirm installed version,
actual output and required downstream effect. A READY installation, HTTP success
or workflow completion label does not replace these checks.

## Investigate the existing request first

| Symptom | Next check |
|---|---|
| Agent is missing from Available Agents | Check whether it is API-only, then inspect its authorized release/installation view |
| Installation cannot be found | Confirm environment, organization, owner and Instance ID |
| Model access is denied | Check the exact configured model and caller grants/requested/issued scopes |
| No runtime messages | Confirm Agent, time range and organization; some entries have no Run ID |
| Workflow is Completed but output is wrong | Inspect its actual output and the matching Agent run |
| Tool authentication fails | Verify the correct connection and intended account's supported reauthorization |
| Stream ends early or write times out | Read the existing run and destination before submitting again |
| Version differs between views | Confirm exact release and installed version before changing anything |

Agent Execution Logs, workflow history, account Runs and audit events answer
different questions. Start with the calling account's run and time, then use
authorized diagnostic views. An empty view is not proof that an action never
occurred. Give support the relevant IDs, time zone, version and redacted error.

## Retry with the right identity of work

For the same uncertain submission, preserve its original body and idempotency
key. Do not reuse that key with changed input. If an earlier request reached a
terminal failure and needs corrected input, create a new logical request and
retain both results. Cancellation or a human decision must use the supported
control for the owned task; reopen it to confirm the resulting state.

Record unresolved requirements and their next action. Retain a failed attempt
when a later correction works. Complete handover only for the observed scope;
do not remove an unmet requirement silently.
