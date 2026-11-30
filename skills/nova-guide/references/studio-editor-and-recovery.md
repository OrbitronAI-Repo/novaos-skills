# Use the Studio editor and recover a draft

First [identify the current deployment and page](environment-and-ui.md). The control names below are examples: use the equivalent visible function in this deployment, confirm the selected organization and resource, and stop the affected action if the equivalent cannot be identified.

Studio is a visual workspace for building and running AI workflows. You arrange blocks on a canvas, configure their inputs, and inspect the results of each execution. Follow [Quick Start](studio-first-workflow.md) to build your first Meeting Notes assistant; use this page to understand the controls you will reuse in other workflows.

## Workspaces and workflows

Your workspace determines which workflows, knowledge bases, agents and connections you can use. Sign in through the address supplied by your organization and select the intended workspace. Create or open a workflow from **Workflows**. Give it a name that describes its purpose.

A **workflow** is the connected process; a **block** is a step; a **run** is one execution with a particular input. A **deployment** makes a selected workflow version available to its intended users. Saving the canvas does not publish those changes to users.

## Canvas, Toolbar and Editor

The **Canvas** shows your blocks and their connections. Open **Toolbar** to find a block by name. Select a block to open its settings in **Editor**. Keep related blocks together and use Note to explain a group of steps. Fit or pan the canvas so that the ports and connected destinations remain visible.

## Connect steps and pass values

A connection determines execution order. A value reference tells a field which data to use. For example, connect Start to Agent, then insert Start's `input` into the Agent message with the reference picker.

```plain
Summarize these notes:
<start.input>
```

The exact reference follows your block and field names. Use the picker instead of guessing a path. Check references again after renaming or replacing a block. For a branch, connect each outgoing port to its intended destination.

## Configure models and credentials

Choose an enabled model alias for the organization and identity that will run this workflow. For a NovaOS-governed model, the block may not show an API Key field; access is supplied through the governed runtime. If the selected provider mode shows a credential field, select the corresponding valid saved credential there. Never place a secret in a prompt. A model name appearing in the picker does not prove runtime authorization.

Write a clear task, include the source input, and say how to handle missing information. Begin with a simple configuration; add tools, memory or structured output when the task needs them. Model-specific settings differ, so use the controls displayed for your selected model.

## Run and inspect a result

Enter a sample input and select **Run**. In the execution panel, select the relevant block and open **Input** or **Output**. Input shows what reached that step; Output shows what it returned. Select the current execution when comparing a changed input.

For a language-model step, read `content` and compare it with the source. If a step fails, inspect that step's input and error before changing other blocks. A red connector labelled Error is an output port; use the execution status and result to diagnose the run.

**Logs** lets you revisit executions, including a workflow that continued after human review. Open the relevant execution and expand the step whose result you need.

## Try the workflow in Editor Chat

Open the Chat control beside the workflow menu. Supply the requested inputs and choose the final value under **Select outputs**. In Meeting Notes, select **Meeting Notes → content**. Send a new note and read its result.

Editor Chat is a way to try your workflow while building it. Follow [Publish a Workflow](studio-publish-and-deliver.md) to configure a separate Chat for end users.

## Use Copilot and reopen a conversation

Copilot is a separate Studio assistant panel; it is not the workflow's **Chat** control. To try it without changing the workflow:

1. Open your workflow in Studio and select **Copilot** in the editor's right-hand panel, beside **Toolbar** and **Editor**. If prompted, choose an available chat model.
2. Send a harmless question about the workflow, such as “Summarize this workflow in one sentence.” Wait for the response to finish.
3. Use the conversation controls to return to or reopen that same conversation. Check that the original message and complete response are visible.

Keep this exercise read-only: do not apply suggested workflow changes. If Copilot or the conversation controls are unavailable, check access with your administrator. Reopening a conversation is a useful persistence check; it does not verify that suggested changes were applied or that another user can access the conversation.

## Keep context in the right place

*   **Variables** share a named value within a run.
*   **Agent Memory** is configured within that Agent's settings.
*   **Memory** reads or writes a specified conversation through a separate block.
*   **Knowledge** retrieves passages from documents prepared in a knowledge base.

Choose the capability that fits the information you want to use. The settings and scope of these features are not interchangeable.

## Try the shared controls

Open the Meeting Notes workflow from Quick Start. Run its first note and inspect **Start → Output**, then **Meeting Notes → Input** and **Output**. Change to the missing-deadline note and run again. Confirm the current input reached the Agent and its `content` identifies Lina with the date **Not provided**. Open Editor Chat and select the same final `content` field. If the output is missing, correct the reference or selected output and retry the same note.

## Continue

Choose a block in [Modules](studio-modules.md), prepare resources with [Knowledge and Connections](studio-knowledge-and-connections.md).

## Check saved settings and recover a draft

A successful run does not by itself prove that every editable field will remain saved. Before leaving a newly configured workflow:

1. Open the workflow menu (**…**) and choose **Export workflow**. Keep the downloaded JSON in an approved location; treat it as potentially sensitive configuration.
2. Reload the workflow. Open the configured blocks and compare their code, input values, conversation identifiers, variable assignments and Response fields with the values you entered.
3. Run a small sample again and inspect the actual downstream output. For the workflow you are configuring, confirm the expected output fields and any required timing or wait settings.

If fields are missing or return to defaults, stop editing that draft and keep the export and affected execution details. Use the import control beside **Workflows** (the down-arrow icon) to select your saved JSON. Import creates a separate workflow. Give the restored copy a distinct name, reload it, compare every required field, and run the sample again. Keep the original draft until the restored copy has been checked. If the exported file lacks the required settings or the imported copy also loses them, contact your administrator with the affected workflow and run; do not publish an incomplete configuration.

This recovery procedure does not guarantee that future edits will remain saved. Repeat the reload-and-run check before relying on a changed workflow.

## Recover a stale Copilot sign-in

If Copilot reports an expired-sign-in error, save your work before reconnecting. Open **Settings → General**, choose **Sign out**, then select **Sign in with NovaOS** and use your existing account. Reopen the same workflow and send a harmless chat message. Refresh the page and confirm that your input and the complete answer remain available.

If the error persists, contact your administrator. Reconnecting does not grant access to another organization; confirm the intended workspace after signing in.
