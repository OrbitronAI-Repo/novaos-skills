# Create and verify your first Studio workflow

First [identify the current deployment and page](environment-and-ui.md). The control names below are examples: use the equivalent visible function in this deployment, confirm the selected organization and resource, and stop the affected action if the equivalent cannot be identified.

Create a meeting-notes workflow that returns a summary, action items and open questions. This guide is for a Studio builder with permission to create workflows. Use the fictional notes first; missing owners or dates should remain "Not provided".
Choose a model and credential enabled for your workspace. Model-specific settings can differ, so follow the controls shown for your selected model and check the result in your own output.
## Before you begin

Sign in to the intended Studio workspace. You need permission to create workflows and an enabled model. Select a saved provider credential only when the chosen mode displays a credential field. Follow [Knowledge and Connections](studio-knowledge-and-connections.md) to prepare model access. Choose the model enabled in your workspace and use the controls displayed for it.

Your workflow: Start → Meeting Notes. Copy the sample notes and prompt below.

## 1\. Create a workflow

Click **\+** beside Workflows and name it **Quick Start — Meeting Notes**. Keep the **Start** block. Open **Toolbar**, add an **Agent** block, and rename it **Meeting Notes**. Connect Start to the Agent if they are not already connected.

**You should see:** two connected blocks on the canvas.

## 2\. Add the sample input

Select **Start**. Add a **String** input named `input` and paste this test value:

```plain
Maya will send the revised proposal. Omar will verify the demo account. The team agreed to keep the initial scope unchanged. No due dates have been provided, and the training date has not been decided.
```


_Select Start, then set the input name, type, and value in the right-hand editor._

## 3\. Tell the Agent what to do

Select **Meeting Notes**. In **Messages**, keep the **User** role and paste:

```plain
Summarize the meeting notes below. Return three sections: Summary, Action items, and Open questions. For every action item include the task, owner, and due date. Use only the supplied notes. If an owner or date is missing, write "Not provided". Do not invent facts.

Meeting notes:
<start.input>
```

In Model, choose an enabled model alias approved for your workspace. Select a saved provider credential through the variable picker only if this mode displays an API Key field. A NovaOS-governed model may not display that field. Keep **Memory** as **None**, and leave tools and response format empty. Use only the settings shown for your selected model; reasoning, verbosity and temperature controls differ by model. Do not copy a model selection from an image if it is unavailable in your workspace.

`<start.input>` passes the note into the Agent. If your Start block has a different identifier, insert its input through the reference picker.

## 4\. Run it and check the answer

Click **Run**. In the bottom execution panel, select the **Meeting Notes** row, open **Output**, and read `content`.

**You should see:** Maya's proposal and Omar's account check with both due dates **Not provided**, and the training date left as an open question. The summary should preserve the unchanged scope. Exact wording can vary.


Open Output in the execution panel to read the summary and action items.

## 5\. Try another note in Chat

Open the **Chat** speech-bubble control beside the workflow menu. Select **Add inputs** if prompted. Under **Select outputs**, choose **Meeting Notes → content**; the header should show `meetingnotes.content`.

Paste this note and click the send arrow:

```plain
Lina will prepare the training slides. No deadline was provided.
```

**You should see:** Lina owns the training slides and the due date is **Not provided**. The first note's tasks should not appear.


The execution panel shows Lina's training-slides task and **Not provided** for the deadline. If the floating Chat result is difficult to read, inspect the latest **Meeting Notes → Output** here.

Compare the two answers with their notes, then replace the sample with your own. Use the module reference to add one new capability at a time.

Stuck? Check the model credential, the Start-to-Agent connection, and the input reference. If Chat is empty, select Meeting Notes → content. If a model reports insufficient credits, ask your workspace administrator to check the provider account.

Start a new run for each independent note and review the returned owners and dates.

## Continue with the basics

[Editor Basics](studio-editor-and-recovery.md) explains shared controls and references. [Modules](studio-modules.md) introduces each block with small examples. Return to [Studio](manual-guide.md) for all guides.

## If the model menu has no choices

If opening **Model** or searching it shows **No matching options found**, pause at step 3. Ask your workspace administrator to restore an available model and confirm the supported model access mode. A model name prefilled in a new Agent block does not establish that the model is available. Do not pair a credential with a different provider just to continue.

After the model can be selected, repeat the original note, the changed note and the output checks above. Until both answers can be inspected, this workflow has not completed the exercise. Keep the draft so you can resume after access is restored.


## If Run rejects the selected model

If the run reports a model-access error or says the requested model is not a NovaOS-governed alias, the selected name has not passed the runtime's model-access check. A name appearing in the picker and a saved provider credential do not establish permission to run it.

Ask your organization administrator for the exact model alias available to this workflow's organization and execution identity. Use [Prepare Models, Connectors and Connections](resource-administration.md) for that handoff. Select the approved alias through the supported model control and repeat both sample notes. Do not replace the provider key or bypass the runtime's access check to make the exercise continue. Confirm the actual answer in Output before proceeding to Chat or deployment.

## Model selection and continuing in Chat

Select an enabled model alias for the organization and identity that will run this workflow. When a NovaOS-governed model is selected, an API Key field may not be displayed; use the model control as shown. Only select a saved provider credential when the selected mode actually displays a credential field. Do not add a key to the prompt. An unavailable or unauthorized alias must be corrected through the supported model control and your administrator's approved model list.

After both sample notes, inspect the actual output. The first answer must identify Maya and Omar and mark both missing due dates as **Not provided**. The independent follow-up note must identify Lina and report the deadline as **Not provided**, without carrying over the earlier tasks.

If Chat shows the finished answer but still displays Stop or disables the input, inspect the associated execution first. When it is completed, reload the workflow and reopen that execution to confirm the same saved result. Continue only after the input becomes available. See [Troubleshooting](studio-troubleshooting.md) if it remains disabled.
