# Define requirements and evaluate a saved Agent answer

## End-to-end example
This example shows how to check an Agent’s answer against requirements set before the run. A manager asks a sample decision-support Agent whether a fictional eight-person team should trial meeting-free afternoons for four weeks while maintaining urgent customer coverage. We save the question and answer requirements, run the Agent, evaluate its saved report and reopen the result.
The Agent runs in Studio Chat. For suite creation and saved-answer evaluation, obtain the supported API client and account access from your administrator. An administrator supplies the evaluation API client and its required permissions. This client is separate from Studio Chat. Use that supplied client to submit a saved answer against its case and scoring settings.
## Save an answer and arrange its evaluation
### The question and the expected answer
**Question:** “Should a fictional eight-person support and design team pilot meeting-free afternoons for four weeks while preserving urgent customer coverage?”
Define the question and answer requirements together before using an evaluation suite. For this practice case, require a comparison of a small pilot with full rollout, trade-offs and disagreement, a controlled-trial recommendation that preserves customer coverage, and exactly two experiment definitions.
The prompt supplied these fictional test values:
*   **Task completion:** completed planned tasks divided by all planned tasks, expressed as a percentage. Baseline 60%; target 75%; stop value 50%. The Operations Lead collects task-board exports.
*   **Urgent customer support:** the 90th-percentile time to first human response. Baseline 45 minutes; target 30 minutes; stop value 60 minutes. The Support Lead collects on-call timestamps.

Both experiments cover weekdays from 13:00 to 17:00 for four weeks. P90 means the response time within which 90% of urgent requests receive a first human reply. The numbers are fictional planning inputs. Use the interface to save the question and expected behavior, then reopen them to confirm they match.


### Inspect the saved answer
Reopen the Agent's saved answer and compare it with the requirements, including formulas, values, responsible roles and time period. These are fictional exercise requirements, not measured outcomes from a business trial.

### Submit a saved answer for evaluation
Submit the saved answer for the same case using the selected scoring rule and the expected behavior stored with the question. Evaluation grades the answer supplied by the client; it does not launch another Agent run. Read back the evaluation and source-execution reference. A score and threshold indicate the configured evaluation outcome; they do not identify a specific correction unless the evaluation returns diagnostic details.
## Use this with your own Agent
Supply a representative question and write the answer requirements before execution. Select a supported scoring rule and threshold, then submit a saved answer from the intended Agent version. Reusing a saved case provides a consistent basis for comparing later answers. Review the returned evaluation with the source answer and its requirements.

## Use a supplied client without inventing an API

The hosted evaluation client and its entry may differ by deployment. Before this exercise, obtain from the deployment owner the actual evaluation entry or supported client, the permitted case/suite operation, required request fields, scoring method and result-read operation. If those details are unavailable, record hosted evaluation as blocked; do not infer an endpoint from a screenshot or this conceptual walkthrough.

For a runnable deterministic local check, [the complete build chapter](build-an-agent.md#evaluate-known-examples) supplies the CLI suite, command and positive/negative result inspection. That local suite does not establish hosted saved-answer evaluation or a live model judge. Keep these two routes separate.
