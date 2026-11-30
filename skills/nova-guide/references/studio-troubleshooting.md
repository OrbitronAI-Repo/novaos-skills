# Diagnose Studio access, blocks and deployed results

First [identify the current deployment and page](environment-and-ui.md). The control names below are examples: use the equivalent visible function in this deployment, confirm the selected organization and resource, and stop the affected action if the equivalent cannot be identified.

Start by identifying where the problem occurs: access, input, processing, a connected service, or deployment. Use the same small input while investigating so you can tell whether a change helped.

## Cannot open Studio or find the workflow

Confirm the address supplied for your organization, signed-in account, selected workspace, and environment. Ask the administrator responsible for Studio access to check the specific workspace and workflow permissions. A NovaOS organization management role alone does not establish Studio editing or deployment access. A workflow in a different workspace or environment will not necessarily appear in the current list.

## Organization management works, but a resource is denied

Confirm the current organization and whether the failure occurs while managing a resource or running the workflow. For NovaOS-governed models and connectors, the organization administrator checks **Manage → LLM Overrides**, **Data Connectors** and **Connections**; a missing platform deployment or approval requires the platform operator. See [Prepare Models, Connectors and Connections](resource-administration.md). Verify the user or Agent that actually makes the failed call and its permitted operation; the configuring administrator's access does not transfer to that caller.

If support has confirmed the required organization permission but the management page still denies access, sign out, sign in again and reselect the organization. Record the page, time and error if it persists. Re-signing in does not create missing permissions, repair provider credentials or prove that the workflow can execute.

## Agent does not receive the current input

Inspect Start's output, then the Agent's Input. Confirm the field name, type, connection, and reference. Use the reference picker to insert the current Start value. Remove fixed sample notes accidentally left in the prompt. If the field was renamed, replace downstream references and rerun both sample inputs.

## Model credential or authorization error

Choose an enabled model alias for the organization and identity that will run this workflow. For a NovaOS-governed model, the block may not show an API Key field; access is supplied through the governed runtime. If the selected provider mode shows a credential field, select the corresponding valid saved credential there. Never place a secret in a prompt. A model name appearing in the picker does not prove runtime authorization.

If Run reports a model-access error, ask the administrator for the exact permitted alias, select it, and rerun the same small input. Changing a provider key does not grant access to an unauthorized model.

For rate-limit or quota errors, check the provider or workspace limit with the administrator and retry according to the returned guidance. Switching prompts does not repair authorization or quota configuration.

## Run completes but the answer is wrong

Read the actual output, not just the completion status. Compare names, amounts, dates, and required fields with the source input. Check whether the message contains clear instructions for missing information and whether unwanted conversation context was supplied.

For Meeting Notes, test the second note with no deadline. The correct behavior is Not provided, with no tasks carried over from the first independent note. For a knowledge answer, inspect retrieved passages before revising the generation prompt.

## Editor Chat is empty

Open **Select outputs** and select the intended final text. In Meeting Notes use **Meeting Notes → content**. Confirm the requested inputs are supplied, send again, and inspect the associated run. If the Agent itself has no output, diagnose that step first.

## Editor Chat has finished but cannot accept another message

Inspect the associated execution first. If its status is completed and the expected answer is present, reload the workflow and reopen the same execution. Confirm that the result is preserved and the Chat input is enabled before sending the next message. Do not repeatedly submit the same operation while its completion is uncertain. If the input stays disabled, report the workflow, time and execution through your agreed support channel.

## Knowledge document uploaded but cannot be found

Open the knowledge base and check the document's processing state and error. Confirm the selected base, query, number of results, and tag filters in the Knowledge block. Try a distinctive phrase from the document with filters removed.

For parsing, storage, or embedding-service errors, retain the displayed error and ask the administrator to repair the relevant service. A filename in the list does not mean that its contents are indexed. Use a small fictional text document to check recovery before retrying a larger document.

## File parsing returns no useful text

Check the selected input mode, supported format and size, and the actual parsing error. For a URL, confirm that the service can access it without relying on your browser's login. Inspect the parsed output before connecting Agent. An image-only or complex document may need a different supported parser; do not assume every uploaded format produces equivalent text.

## Tool is visible but execution fails

Check the selected account or server, the operation's required fields, and your permission to execute it. Read the tool result for nested authorization or input errors. Test a designated read-only record. For a missing record, verify the identifier and organization instead of repeatedly reconnecting the account.

After a timeout on an operation that changes data, check the external system before resubmitting. The action may have completed even if the response was lost.

## Human review does not continue

Find the paused execution and open its intended resume interface. Confirm the reviewer has access and supplied the expected Resume Input fields. Inspect the subsequent decision branch. Check that rejection does not reach the protected action. A notification or an open approval screen alone does not mean the run resumed.

## Deployed Chat is unavailable or shows an older result

Open the deployment's Chat tab. Check the **Live at** URL, output selection, access mode, and allowed audience. Inspect General's live version and confirm that the latest workflow changes were redeployed. Then retry the exact same input through the consumer link.

A working editor session does not prove that an end user has access. Verify with an intended recipient account without widening access merely to make a test pass.

## Slow or expensive runs

Inspect block durations and available usage information. Reduce unnecessary model calls, shorten oversized inputs, and retrieve only relevant passages. Use deterministic transformations where they meet the need. Keep dependent work sequential and consider Parallel for independent work. Recheck output quality after changing model or prompt settings; available cost information depends on the provider and deployment.

## Request help

Use the Studio Help entry where available, or the support channel agreed with your NovaOS contact. Include:

*   The Studio address and workspace you are using.
*   Workflow name and the relevant execution from Logs.
*   Timestamp with timezone and whether the run was manual, Chat, API, schedule, or event-triggered.
*   Short reproduction steps and a fictional or redacted sample input.
*   Expected result, actual result, and the first failing block's error.
*   A screenshot with credentials and unrelated customer information removed.

Do not include passwords, API keys, session cookies, or entire private documents. If the issue needs private evidence, use the secure exchange method agreed with support.

## Scope and compatibility

Use the features, limits, and fields available in your delivered workspace. A Toolbar entry does not mean its external provider is connected. Studio Chat, Marketplace Chat, Agent memory, the Memory block, and SDK capabilities have different configuration surfaces. Verify the particular surface you use rather than transferring settings by analogy.

## Continue

Return to [Editor Basics](studio-editor-and-recovery.md) for the editor, [Knowledge and Connections](studio-knowledge-and-connections.md) for integrations, or [Publish a Workflow](studio-publish-and-deliver.md) for deployment.
