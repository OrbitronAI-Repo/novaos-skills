# Prepare Studio documents, models and connections

First [identify the current deployment and page](environment-and-ui.md). The control names below are examples: use the equivalent visible function in this deployment, confirm the selected organization and resource, and stop the affected action if the equivalent cannot be identified.

Prepare the documents, model access and connections needed by your Studio workflow. This guide is for builders working with an organization administrator. Start with the fictional library document, then test each resource through the workflow that will use it.

Prepare a resource once, then select it in the corresponding [Studio module](studio-modules.md). Follow [Quick Start](studio-first-workflow.md) before adding services.

## Agree the resource handoff

When this workflow uses NovaOS-governed resources, an organization Owner or Tenant admin prepares the permitted resources in **Org Console → Manage**: **LLM Overrides**, **Data Connectors** and **Connections**, as applicable. Platform deployment and catalog approval belong to the separately authorized platform operator. A catalog entry is not the organization's connector authorization record or an authenticated Connection. See [Organization Console — Manage Your Organization](organization-console.md) and [Prepare Models, Connectors and Connections](resource-administration.md).

Keep the configured organization, resource identifiers and intended user or Agent with the handoff. Reopen the saved configuration, then perform one small permitted read through the workflow and inspect its actual result. Organization management rights do not themselves grant Studio editing rights or every downstream permission. Studio-specific provider credentials and external MCP setup below remain separate; configuring them does not automatically configure an SDK runtime.

## Prepare a document for a grounded answer

**Goal:** Make a known source available for retrieval, then use it to answer a question. **Prerequisites:** Studio workspace access, a supported fictional document, storage and embedding configuration, and access to the required model.

### Step 1 — Choose your workspace and library

Open **Knowledge Base** and choose the tutorial library in the correct workspace. Use the fictional source in the Knowledge bases section below.

### Step 2 — Add the source file

Open **Add Documents**, choose `studio-tutorial-library.txt` and choose **Upload**. Wait for processing to finish before searching.

### Step 3 — Confirm the saved document and processing state

Check the filename, chunk count and status. Reopen the library after processing. If processing fails, follow the error and recovery guidance below before continuing.

### Step 4 — Test retrieval and the answer

Open [Grounded Library Answers](examples.md), select this Knowledge Base in **Search Library**, and run the borrowing question. Inspect **Answer → Output** and compare the returned quotation with the source.

**Expected result:** A processed source, a retrieved passage and an answer that matches that passage. Upload success alone does not demonstrate retrieval or answer correctness. Continue with the full worked example for the reference-code question, unsupported-question branch and downloadable workflow.

## 1\. Knowledge bases

### Supported files and embedding setup

**Use TXT for this tutorial.** The upload picker may list PPT and PPTX, but appearing in the picker does not prove a file can be uploaded, processed and retrieved. If a presentation returns `Failed to upload`, export its content to a supported PDF or save the text as TXT or Markdown, then verify processing and retrieval. Do not rename the extension to make a file appear supported.

Use TXT, Markdown, DOCX, PDF or XLSX for these exercises. Check that processing finishes, the document is Enabled and chunks exist, then test retrieval.

Use the embedding model configured for your library. This walkthrough uses the embedding model your administrator configured. An embedding model turns document text into numeric vectors for retrieval; it is separate from the model that generates an answer.

Another configured embedding model can also be used for the Markdown and PDF workflow when it and its matching vector configuration are enabled. After processing, reopen the document, confirm it is Enabled and has chunks, and search an exact phrase from the source. Do not change an existing library's model or vector dimensions without the supported migration procedure; create a separately configured tutorial library when comparing models. If indexing fails, keep the original error and have the administrator correct the processing or storage configuration before reindexing.

**Use:** Open **Knowledge Base → Create**, name it **Studio Tutorial Library**, and add a small file under **Upload Documents**. Complete creation and wait for document processing to finish.

**Example:** Save the following as `studio-tutorial-library.txt` and upload it:

```plain
Studio Tutorial Library — Fictional Reference

This document contains invented facts for a product tutorial. It is not company policy.

The tutorial library opens at 9:00 AM and closes at 5:00 PM from Monday to Friday.
A tutorial library book can be borrowed for 14 days.
A borrower may renew a book once for an additional 7 days.
The tutorial support desk is in Room Cedar.
The tutorial reference code is cedar-sample.
```

Select the base in a Knowledge block, choose **Search**, set **Number of Results** to 3, and ask `How many days can a tutorial library book be borrowed?` Expect a passage containing `14 days`.

**If it fails:** The document appears in the list but search has no result. Check processing completed and the correct base is selected. If processing reports an error, correct the file or ask the administrator to resolve the service error before searching again.

## 2\. Model credentials

**Use:** Choose an enabled model alias for the organization and identity that will run this workflow. For a NovaOS-governed model, the block may not show an API Key field; access is supplied through the governed runtime. If the selected provider mode shows a credential field, select the corresponding valid saved credential there. Never place a secret in a prompt. A model name appearing in the picker does not prove runtime authorization. Check every Agent or Router block. If an imported workflow selects an unavailable model, replace it with an enabled model your administrator has made available, and review the settings displayed for it. Check downstream Agent blocks as well as the first block. Ask your administrator for missing model access or, when the selected mode requires it, a valid saved provider credential.

**Example:** Ask Agent to extract the owner from `Maya will send the agenda.` Expect Maya.

**If it fails:** The model rejects authentication. Select a valid saved credential or ask the administrator to reconnect it, then retry. Do not paste a key into the prompt.

## 3\. A read-only MCP connection

Use a supported MCP connection to call a tool without leaving your workflow. For a first example, ask your workspace administrator to make the Microsoft Learn MCP server available using [Microsoft's connection instructions](https://learn.microsoft.com/en-us/training/support/mcp-developer-reference).

**Example:** In MCP Tool, select the Microsoft Learn connection, choose `microsoft_docs_search`, and enter `Azure Blob Storage` as the query. Run it and inspect the returned descriptions and source links.

**If it fails:** The tool is absent. Recheck that the selected connection is the Microsoft Learn server and refresh its tool list. Correct missing arguments before running again. This exercise uses MCP Tool; a platform-provided NovaOS MCP Server is a different module.

## 4\. Installed agents

NovaOS AI Agent calls an agent that is already installed in your workspace. Follow the selected agent's documented input.

**Example:** The introduction-agent lesson in [Modules](studio-modules.md) asks `How do CLI and Marketplace work?` and reads the returned explanation.

**If it fails:** The demonstrated agent is not installed. Ask your workspace administrator to provide the tutorial agent before following that particular lesson. Do not copy an identifier from a different workspace.

## 5\. A NovaOS MCP Server

Use **NovaOS MCP Server** to call a tool published through your NovaOS workspace. This is separate from the external **MCP Tool** connection above.

**Before you begin:** Your administrator must identify and make available the workspace server that exposes a collection-listing tool. This example lists collections; it does not upload a document or search its contents.

**Try it:**

1. Connect **Start → NovaOS MCP Server**.
2. In **MCP Server**, select the server provided for this exercise. In **Tool**, select the collection-listing tool your administrator named. It requires no parameters. If reusing a block from another tool, clear the old arguments first; the execution's **Input** should show `arguments: {}`.
3. Select **Run**, open the latest execution, and select the block's **Output**. Read `result.collections`. An empty array (`[]`) is a valid result when the current workspace has no collections.
4. Reload and reopen the same execution to inspect its saved output. In a later step, use the reference picker to select the returned collection list.

**If you get stuck:** A tool name in the picker does not guarantee that it can execute. If the output contains `Tool not found`, check the selected server and tool, refresh the available options, and ask your administrator to resolve the service if the error remains. Inspect the tool output even when the overall execution says **completed**. Use the Knowledge example above when your goal is to upload a document and retrieve a passage.

## Passage retrieval and graph answers

The upload, indexing and Search steps in this guide retrieve document passages. They do not automatically build or validate a knowledge graph. Use passage retrieval for the library questions above. For questions that require relationships across documents, follow the GraphRAG setup and source-verification steps in [Models, Knowledge and Memory](knowledge-and-models.md) after confirming that your workspace has the required graph tools and configuration.

## Recover from a document-processing failure

A damaged document can appear in the library with **Failed** and no chunk count even after the upload closes. Keep that failed entry while checking the error. Create a valid replacement from the original content, give it a distinct filename, and use **Add Documents → Upload**. Do not repeatedly retry an unchanged damaged file.

For a fictional exercise, save this text as `recovered-document.txt`:

```plain
This fictional tutorial document replaces a damaged PDF. The recovery code is maple-recovery-sample.
```

Wait until the replacement is **Enabled** and has at least one chunk. Reload the library to confirm it remains available. In a Knowledge Search block, select the same library and ask `What is the recovery code in the fictional document that replaces a damaged PDF?` Inspect the returned passage for `maple-recovery-sample`. If an Agent writes the answer, compare its quotation with that passage. Upload or indexing success alone is insufficient.

The failed document and its replacement are separate records. Do not assume the replacement overwrote or repaired the failed record. For a processing timeout or a service error that persists with a valid small file, retain the filename and error and ask the administrator to check the processing service before retrying.

## Connect a question to the Knowledge block

For a standalone retrieval exercise, define a String Start input named `question`, connect Start to Knowledge, select the prepared collection and use the reference picker to map Start → question into the Knowledge query. Begin with Search and inspect the returned chunks directly before adding an answer model. Run one question whose answer is in the synthetic source, then a different question the source cannot answer. An empty or irrelevant result needs diagnosis or an explicit unsupported answer, not a fabricated citation.
