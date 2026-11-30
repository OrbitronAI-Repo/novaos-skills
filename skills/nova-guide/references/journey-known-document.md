# Ask a grounded question about a known document

First [identify the current deployment and page](environment-and-ui.md). The control names below are examples: use the equivalent visible function in this deployment, confirm the selected organization and resource, and stop the affected action if the equivalent cannot be identified.

## The outcome you want

**Goal:** Obtain an answer you can compare with a designated source. The value is knowing where the answer came from and recognizing when the source does not support it.

**Scenario:** A colleague asks how long a book can be borrowed. The fictional tutorial document contains a 14-day policy. A separate question asks for its reference code, cedar-sample.
## Choose your starting point
*   **I am preparing the Studio exercise.** The Studio builder completes Steps 1–2 and supplies the prepared workflow and source document. Confirm that each participant has the access listed under Before you begin.
*   **I have access to that prepared exercise in Studio.** Confirm those prerequisites, then start at Step 3. Steps 3–4 use Studio controls and this example's configured outputs.
*   **I received a published Studio Chat link, installed Agent or business application.** Use the task and input instructions supplied with that entry. Ask its delivery owner which documents it can use and how to check or reopen its answers. If that information is missing, use [the access checklist in Journey 1](journey-first-access.md); for help with a result, use [Journey 6](journey-reopen-result.md).

## Before you begin

**For this Studio exercise,** you need access to the correct Studio workspace, the fictional source document, a Knowledge Base with working storage and embedding configuration, an allowed model and the worked-example workflow. Follow the source and workflow preparation instructions in [Grounded Library Answers](examples.md). Read [Knowledge and Connections](studio-knowledge-and-connections.md) for resource setup.

**Starting input:** The tutorial document and a precise question. **Completion:** A source-linked answer that matches the document, with an explicit review path for unsupported questions.

## Step 1 — Select the workspace and add the source

In Studio, select the intended workspace. Open **Knowledge Base** and choose the library where the document belongs.

Choose **Add Documents** and select the bundled [fictional library source](studio-library-source.md). Confirm that the deployment accepts Markdown; otherwise save its exact text to a plain-text file supported by that upload control. Choose **Upload** and wait for processing before moving on.

## Step 2 — Verify the document and connect retrieval

Reopen the library and check the filename, chunks and processing state. If parsing failed, resolve that state before asking a question.

Open the worked-example workflow. Select **Search Library**, choose this Knowledge Base, retain **Search**, and set **Number of Results** to `3`. Confirm that the query uses the cleaned question.

## Step 3 — Ask a question and inspect the current run

In **Start → question**, enter **How long can I borrow a book?** Choose **Run**, then select the new execution rather than an older run.

Open **Answer → Output**. Inspect `status`, `answer`, `source` and `quote`.

## Step 4 — Verify the answer and try a boundary

Compare the quotation and answer with the source document. Reopen the saved run to ensure you can retrieve the same result.

For a second, separate run, ask **What is the library reference code?** Compare the returned `cedar-sample` with the document.

Try an unsupported parking-fee question using this Studio worked example's recovery instructions. Its configured **Needs Review** branch should handle the unsupported question rather than inventing a price. Other delivered Agents or applications may use a different review or support route; follow their supplied instructions.

**You are done when:** The supported answer matches its source, can be reopened, and the unsupported question follows the documented review path. A quoted substring alone does not establish that an answer is relevant or complete.

## Check meaning as well as an exact phrase

After the supported question works, ask the same question in different words. For the library exercise, try **When must I return a borrowed book?** Compare the answer with the same 14-day policy rather than expecting identical wording.

Check that each citation identifies a document in the intended collection and that its quoted passage supports the specific claim beside it. A real citation to an unrelated passage is not enough. Keep the source document unchanged while comparing the two questions, and inspect the saved result of each request separately.

If you replace or correct the source document, wait for the new ingest to finish and repeat the relevant question. Follow the document's supported update/removal procedure so that an obsolete copy does not silently remain available to retrieval.

## Complete setup and example

[Grounded Library Answers](examples.md) provides the source-document and workflow instructions for this exercise.

## If the journey stops

Check workspace selection, processing state, resource access and the selected execution. For unsupported content, use the review branch. For parsing or retrieval configuration failures, follow the corresponding procedure before submitting more questions.

## Continue your work

Use [Journey 5](journey-review-before-action.md) if the answer will inform a reviewed action, or [Journey 6](journey-reopen-result.md) to investigate execution and resource problems.

[Back to User Journeys](user-journeys.md)
