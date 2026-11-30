# Validate a first Studio workflow

This is a Studio builder exercise, separate from building an SDK 2.x / A2A Python Agent. Use the intended workspace, permission to create workflows and a model enabled for the execution identity. Start with fictional notes and no external action.

## Prepare the small example

Create a workflow with connected **Start** and **Agent** blocks. Give Start a String input and insert that input into the Agent message using the reference picker. Ask the Agent for a summary, action items and open questions, using only the supplied note and marking missing owners or deadlines as not provided. Select an enabled model alias and a saved provider credential only when the chosen mode presents the matching credential field; do not place a secret in the prompt. Leave memory and extra tools off for this exercise.

## Run and check two independent inputs

1. Supply a fictional note containing a decision, an action with an owner and a deadline, and an unresolved question. Run the workflow and open the current Agent block's **Output**. Compare its `content` with the note rather than treating the execution status as the answer.
2. Provide a different fictional note with an action and no deadline. Start a new run. Check that the new owner and task match this note, its missing deadline remains not provided, and the earlier note's actions do not carry over.
3. If using the editor's Chat test, select the Agent's `content` as its output. If Chat is blank, inspect that output selection and the associated execution. Reopen the saved result to confirm the same answer.

The *Quick Start — Build Your First Workflow* user-manual chapter directs builders to “Start a new run for each independent note”. A model name in a picker alone does not prove the execution identity can use it. If no model is selectable or a run reports a model-authorization problem, stop and obtain the approved alias for the intended organization and identity; do not bypass access checks or pair an unrelated credential. If the Agent receives empty or old input, check the block connection and reference picker before rerunning.

Continue with [Studio editor and recovery](studio-editor-and-recovery.md) before adding more capabilities. A successful exercise does not publish the workflow or verify another user's access.

## Understand the citation checker

The bundled workflow checker tests source presence and an exact quoted substring with its configured minimum length. It does not prove that a quotation is a complete sentence, relevant to the question, or enough to support the answer. A prompt can request those stronger properties, but they still require reviewing the returned sentence and source context. Include a short substring, an unrelated real quotation and an unsupported question among the negative examples; treat automatic passage matching as one check, not factual acceptance.
