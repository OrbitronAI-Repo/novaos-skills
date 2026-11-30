# Choose and use Studio modules

> **Before you begin:** Choose a module for a specific operation and follow its matching lesson. Connected models, Agents and tools require their own access and configuration; a module on the canvas does not make its dependency available.

Use this page to learn one module at a time. The numbered lessons below include copyable inputs and expected results. Use the written instructions for the model and resources available in your workspace. Start with [Quick Start](studio-first-workflow.md), then read [Editor Basics](studio-editor-and-recovery.md) for shared controls.

## Choose a module

### Input and output

*   **Start** defines the input fields received by a workflow. If Agent receives an empty value, enter a Start sample and select its matching reference. Lesson 01.
*   **Agent** uses your instruction, input and selected model to produce an answer. If authentication fails, check the selected model and its supported access mode; select a saved provider credential only when that mode displays a credential field. Lesson 01.
*   **Response** returns selected fields from a previous step. If it is empty, map Agent content again; also check Chat's selected output. Lesson 01.
*   **Note** explains the canvas to other people. It does not execute; put instructions for a model in Agent Messages. Lesson 01.

### Data and tools

*   **API** makes an HTTP request. A 401 response requires the correct credential, not a different prompt. Lesson 02.
*   **Function** transforms a value using a small piece of code. An empty result often needs an explicit return statement. Lesson 02.
*   **Variables** stores a named value for the current run. Assign it before a later step reads it. Lesson 02.
*   **File** extracts document text. Use a URL accessible to the service; a browser-only private link may fail. Lesson 13.
*   **Knowledge** retrieves passages from a prepared knowledge base. If nothing is returned, check processing, the selected base and filters. Lesson 11.
*   **Memory** stores and retrieves messages for the specified conversation. Use the same conversation identifier when reading what you saved. Lesson 09.
*   **MCP Tool** calls an operation exposed by a connected MCP server. Check the chosen tool and its required arguments. Lesson 14.
*   **NovaOS AI Agent** calls an installed agent. The example requires that agent and its supported input. Lesson 12.

### Flow control

*   **Condition** routes using an explicit comparison. If the wrong branch runs, check value type, spelling and output-port connections. Lesson 03.
*   **Router** uses a model to route by meaning. If destinations overlap, make their descriptions distinct. Lesson 04.
*   **Loop** repeats work. Keep the repeated Function inside the Loop and use its current index. Lesson 05.
*   **Parallel** runs independent branches. Supply each branch's inputs first; use sequential steps when one depends on another. Lesson 06.
*   **Workflow** calls another workflow. If an input is missing, map the fields required by the child Start block. Lesson 07.
*   **Wait** delays the next step. A fixed delay does not verify that an external job has completed. Lesson 02.

### Validation and human input

*   **Guardrails** checks the selected validation rule. For Valid JSON, correct malformed syntax and rerun; valid syntax alone does not establish factual accuracy. Lesson 08.
*   **Human in the Loop** pauses for a person's reply and then continues. To make approval and rejection differ, route the reply through Condition. Lesson 10.

## Shared setup

You need a workflow you can edit and run in the intended workspace. Prepare an approved model for Agent and Router, a saved provider credential only when the selected mode displays a credential field, and the specific document, server or installed Agent for the lessons that use them; see [Knowledge and Connections](studio-knowledge-and-connections.md). Start with fictional inputs and inspect the latest execution after every change. Use the reference picker for actual block names and returned fields rather than copying an identifier from another workflow.

## Learn Studio through short examples

Each lesson focuses on one small workflow. Follow its setup, run the supplied input and compare the result with the written checks.

## 01 — Start, Agent, Response and Note

Build **Start → Agent → Response**, with a Note alongside the chain. Define a String input named `input`. In Agent, choose an enabled model, use no tools and Memory=None, and paste:

```plain
Summarize only these supplied facts in one sentence. <start.input>
```

Use the reference picker for the actual Agent name. In Response, select **Editor** and return a `summary` field mapped to the Agent's `content`. The Note explains the flow and does not execute.

### Start

Define a **String** field named `input` and enter the note to summarize. Start supplies that field to the next block. Select **Start → input** through the picker in Agent Messages. If the Agent sees an empty note, check the current Start value and its reference.

### Agent

Choose an enabled model alias approved for the workflow's organization. Select a saved provider credential only if this mode displays an API Key field. Then supply the prompt above and the Start reference. Agent returns generated text in `content`; compare it with the source before passing it on. If authentication fails, confirm the exact permitted model alias and the access mode with your administrator before rerunning. Correct a credential only when that mode requires one.

### Response

Use Response to choose which fields the workflow returns. Map `summary` to the Agent's `content` and inspect the Response output. An empty `summary` needs a corrected upstream reference; Chat also requires its final output to be selected.

### Note

Add a Note beside the chain to explain its purpose, for example `Summarize only the supplied meeting facts.` A Note has no runtime input, output or execution step. Put instructions that the model must follow in Agent Messages, not in the Note.

### Try the complete flow

Run `Maya sends the proposal. Omar reviews it. No deadlines were provided.` Then try `Lina prepares the slides. The due date is not provided.` The summary should preserve each person's task and identify every missing deadline as not provided; none of these notes supplies a date.

## 02 — API, Function, Wait and Variables

Build **Start → API → Function → Wait → Variables → Response**. Use a GET request to `https://jsonplaceholder.typicode.com/todos/1`. In Function, take the API's `data` and return its title in uppercase. Use the picker for the API reference in this small example:

```javascript
const todo = <api1.data>;
return { title: todo.title.toUpperCase() };
```

Set Wait to **1 second**. Define a Plain variable `resultTitle`, assign the Function's title, and return it in Response alongside the Wait status.

### API

Configure the GET method and sample URL above; this public sample does not require a private account. API returns `data`, which the Function reads. If a request fails, inspect its HTTP status and error before changing the transformation. A 401 from your own endpoint requires the correct authentication.

### Function

Use the code above to transform the returned object. It expects `data.title` to be text and returns an object with `title`. Inspect that field in Function Output and select it through the picker for the next step. If it is empty or the code fails, check the incoming object and the explicit return statement.

### Wait

Set the delay to **1 second** and inspect its status before the next step. Wait delays execution; it does not check whether an external task is ready. For an external task, use that service's status result to decide whether to continue.

### Variables

Open the workflow menu (**… → Variables**), choose **Add new variable**, set the name to `resultTitle`, keep **Plain**, and press **Enter** to commit the name. Close the variables panel. In the **Variables** block, select `resultTitle` and map the Function's returned `result.title` using the picker. Then use the variable picker in Response; it inserts the reference for the current workflow. Its value belongs to the current run, not conversation storage. If the value is missing, check that the name was committed and that the assignment step ran first.

### Try the complete flow — continued 2

Run once, then change the URL suffix to /2 and run again. You should see DELECTUS AUT AUTEM, then QUIS UT NAM FACILIS ET OFFICIA QUI. Wait adds a one-second pause. The endpoint contains public sample data; use your organization’s sample endpoint if external access is restricted.

## 03 — Condition

Build **Start → Condition → Approved / Review**. Add String input `input`. Set the condition to `<start.input> === "approve"`. Connect the If port to Approved and the Else port to Review; configure distinct Response values `approved` and `manual-review`.

Run `approve`, then `review`. The first input should reach Approved; the second should reach Review. Check that the Else port connects to Review. This example only returns a label; it does not grant permission or approve an external transaction. A misspelled value such as `Approve` does not match the exact comparison.

## 04 — Router

Build **Start → Router → Billing / Support**. In Start, define a String input named `input`. Add two destination Response blocks named Billing and Support, returning distinct labels `billing` and `support`. Connect both as Router destinations. Select an approved model and any credential required by its displayed access mode. Insert Start → input with the reference picker in the request slot below; adapt the displayed reference to this workflow:

```plain
Route invoice, payment and pricing questions to Billing. Route bugs, errors and login problems to Support. Select exactly one connected block. Request: <start.input>
```

Run “I need a copy of my invoice.” and “I cannot log in. The page shows an error.” The first should reach Billing; the second should reach Support. Use Condition for an exact rule and Router for decisions based on meaning. Inspect the selected destination and that branch's output. If the wrong branch runs, check the input reference and make the destination descriptions more distinct before retrying both inputs.

## 05 — Loop

Add a Loop container and put a Function inside, connected from the internal Start. Choose **For Loop**. Use the picker's **`<loop.index>`** to return the current index and index+1. Run with 2 iterations, then 3.

You should see two Function results, then three. The third iteration has index=2 and value=3 because the index starts at zero. Keep the Function inside the Loop container. Inspect each iteration in the execution panel. Use the Loop output and reference picker to identify the combined result available to a later block; do not reuse a single iteration's value as if it were the full set.

## 06 — Parallel

Add a Parallel container and put a Function inside. Choose the count mode. Use **`<parallel.index>`** to return each branch's index and a distinct label. For example, return an object with the branch index and a label such as branch-1. Run with 2 branches, then 3.

You should see two branch results, then three with indices 0, 1, and 2. Select each branch in the execution panel to read its output. Independent branches must receive their inputs before they start; use sequential blocks if one needs another's result. For a following block, select the container's available result through the picker and confirm it includes the expected branches.

## 07 — Workflow

Add **Start → Workflow**. Select the summary workflow you created and ran in lesson 01 and map its `input`. Run `Iris will prepare the agenda by Friday.` Then replace it with `Noah will review the outline. No deadline was given.`

The returned summary should say Iris owns the agenda and is due Friday. For the second input, it should name Noah and leave the deadline unspecified. Open the Workflow output to read the child workflow’s result. If the child reports missing input, compare its Start fields with the mappings in this block and rerun the same note after correcting them.

For Loop and Parallel, insert the container's actual index with the Function reference picker. For the Loop example, the inserted reference may appear as `<loop.index>`:

```javascript
const index = <loop.index>;
return { index: index, value: index + 1 };
```

For Parallel, select its index through the picker instead:

```javascript
const index = <parallel.index>;
return { index: index, label: "branch-" + (index + 1) };
```

The angle-bracket references are Studio expressions resolved before execution, not standalone JavaScript. Use the actual reference inserted for this workflow. Set the visible iteration or branch count to 2, inspect each result, then change it to 3. If this UI uses different controls, identify their purpose before continuing.

## 08 — Guardrails

Add **Start → Guardrails**, define a String input and map it to the value being checked. Choose **Valid JSON**. Run `{"status":"ready","count":2}`: expect passed=true. Replace it with `{status:ready}`: expect a parse rejection. Restore valid JSON and rerun.

You should see `passed: true` for valid JSON and a parsing error for malformed JSON. Correct the input and run again. Select the latest execution, select **Guardrails → Output**, and inspect the actual validation result. A **completed** execution label alone does not establish that validation passed. After refreshing, select **Output** again if the panel shows Input. If an earlier error notification remains after a successful retry, compare its message with the latest block output before dismissing it. Valid JSON checks syntax; it does not check whether the values are true or meet a business policy.

## 09 — Memory

Add **Start → Memory**. Use a new tutorial-only Conversation ID. Get Memory first to confirm it is empty. Switch to Add Memory and store a user message: `Tutorial preference: use concise English answers.` Switch back to Get Memory with the same Conversation ID.

Get Memory should now return the message you stored. Use the same Conversation ID when retrieving related messages, and a different ID for an independent conversation. If the message is missing, compare the Conversation ID used for Add Memory and Get Memory, and inspect the saved message before retrying. This exercise does not establish a retention period or sharing across workspaces.

## 10 — Human in the Loop

Build **Start → Human in the Loop → Response**. Set a fictional `reviewPrompt` as Paused Output, add a String Resume Input named `decision`, and leave Notification unset. Configure the final Response to return `continued-after-review`.

Run, open the returned review URL, enter `reviewed`, and click **Resume Execution**. Refresh the review page. Then open the same execution in **Logs** and inspect the downstream Response.
The review page should show one resumed request and no pending request. In **Logs**, inspect **Response → Output** for `continued-after-review`.
The input is the review prompt; the reviewer supplies the String `decision` when resuming. The fixed Response in this example only confirms that execution continued. To use this pattern for approval, add a Condition after the review step to route approval and rejection to different outcomes. Test both values before connecting a consequential action. If execution stays paused, check the review URL, reviewer access and required Resume Input.

## 11 — Knowledge

Prepare Studio Tutorial Library using the sample file in [Knowledge and Connections](studio-knowledge-and-connections.md). Wait for processing to finish. Add Start → Knowledge. In the visible Start input editor, create a String field named `question`. In Knowledge, choose Search, select your knowledge base, and set Number of Results to 3 where that control is offered. Use the reference picker in the Knowledge query input to select Start → question; inspect the actual inserted reference instead of guessing a block ID. If this UI exposes a different query control, identify its purpose before continuing.

Set Start → question to “How many days can a tutorial library book be borrowed?” and run. Then replace that same input with “What is the tutorial library reference code?” and run again. Open the Knowledge output. You should find the passage containing 14 days and cedar-sample. Knowledge returns source passages; add an Agent after it if you want a written answer. If the expected passage is absent, check that processing completed, the correct base is selected and filters are not excluding the document.

## 12 — NovaOS AI Agent

Build Start → NovaOS AI Agent. Under Select Agent, choose an agent installed in your workspace. Use an input supported by that agent. Leave Session ID empty for a new conversation, then click Run and select the Agent output.

For an introduction Agent that supports this question, ask “How do CLI and Marketplace work?” Read its returned content for the explanation. Other agents accept different inputs; use the example supplied with your selected agent. If no agent is listed, ask your workspace administrator to install one. For a failed step, use [Troubleshooting](studio-troubleshooting.md). Return to [Studio](manual-guide.md) to choose another guide.

## 13 — File

### Step 1 — Configure the file

Add **File** after Start. Keep **Select Input Method → File URL** and enter [the W3C sample PDF](https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf).
### Step 2 — Inspect extracted text

Run, select **File → Output**, and confirm `combinedContent` and `files[0].content` contain `Dummy PDF file`.
### Step 3 — Pass text downstream

Add a **Function** downstream. Use the picker for the actual File block and return its `combinedContent`, for example:

```javascript
return { parsedText: <file1.combinedContent> };
```

### Step 4 — Inspect the downstream result

Run and inspect **Function → Output**. Its `result.parsedText` should contain `Dummy PDF file`.
### Step 5 — Test recovery and reopen the result

To test missing-input recovery, clear File URL and run. Expect `Missing required parameter: filePath`; do not use an old successful output as this run's result. Restore the sample URL and rerun. Inspect the latest File and Function outputs, then refresh and reopen that execution.

For download failures, inspect the actual error. A private URL may not be accessible to the service. Use a document URL the service can read and rerun. URL mode does not establish that uploaded-file mode works.

## 14 — MCP Tool

**Use:** Prepare the Microsoft Learn connection in [Knowledge and Connections](studio-knowledge-and-connections.md), then select it in MCP Tool.

**Example:** Choose `microsoft_docs_search`, query `Azure Blob Storage`, and inspect the returned explanations and source links.

**If it fails:** The chosen server has no matching tool. Select the intended Microsoft Learn connection, reload the tool list, fill the required query and repeat the read. Check the actual tool response rather than relying only on the overall workflow status.

## 15 — NovaOS MCP Server

This module selects tools made available through your NovaOS workspace. It requires an available server, a discovered tool and access for the current workspace. For a first external read-only tool, use the Microsoft Learn **MCP Tool** example in lesson 14.

**Example:** Follow the collection-listing exercise in [Knowledge and Connections](studio-knowledge-and-connections.md). It requires the server your administrator has provided with a collection-listing tool. Send no arguments and inspect `result.collections`; an empty list can be a valid result. Other tools require the arguments shown by their own schema.

**If it fails:** No server or tool is available, or discovery returns an error. The module is not ready to run in that workspace. Ask the administrator to check server availability and access. Do not copy a server identifier from another workspace or treat the workflow's overall status as a successful tool result.

## Organization resources and the running workflow

For modules using NovaOS-governed resources, ask the organization administrator to confirm the permitted model, connector or Connection in the same organization; see [Prepare Models, Connectors and Connections](resource-administration.md). A platform catalog entry, organization authorization and a configured Connection describe different preparation steps. Test the selected operation through the actual workflow identity. The administrator's successful configuration does not establish that the workflow can execute it. Studio saved credentials and direct external MCP connections still use their own supported setup described above.

## When to use the SDK

Studio workflows do not require a Python SDK installation. Choose the SDK only when you need custom Python behavior or an application that calls agents. The [SDK Build and Call guide](build-an-agent.md) explains the corresponding SDK capabilities, including branching, repetition, tools, knowledge and human input. Connections must be configured for the environment where each example runs.

## Verify saved settings before continuing

After building a lesson, export a backup and reload the workflow before relying on it. Check that block code, inputs, variable assignments and Response fields remain intact, then run the supplied sample again. If settings disappear or revert to defaults, follow [Editor Basics — Check saved settings and recover a draft](studio-editor-and-recovery.md). Do not interpret an earlier successful run as proof that the current saved configuration is complete.
