# Trace an execution and reopen the same saved work

First [identify the current deployment and page](environment-and-ui.md). The control names below are examples: use the equivalent visible function in this deployment, confirm the selected organization and resource, and stop the affected action if the equivalent cannot be identified.

## The outcome you want

**Goal:** Know whether the resources a task needs are usable, understand its consumption and find the evidence behind a result or failure. The value is being able to repeat useful work and diagnose problems without guessing.

**Scenario:** A user checks an unexpected result and gathers the information needed for help. When resource settings need investigation, an authorized administrator checks them against the same task and intended caller.

## Start with what you can see

If you are checking your own task, start here. You can collect the visible result and ask for help without access to the administration console.

1. **Open the same conversation or task.** Note the organization, Agent, time, input and visible response. Keep the task or run reference if the interface provides one. If you are using the Portal or a business application and it will not open or rejects the request before creating a run, use **Trace a Portal-to-application access failure** below. For an SDK or tool-discovery failure with no task or run yet, retain the caller, selected tool, time and redacted error; check the configured tool connection and permissions in [Tools and Other Agents](tools-and-approval.md).
2. **Read the current state and requested next action.** If the task asks for your input, supply the requested information in that task. If it requests approval, follow [Review before an action proceeds](user-journeys.md) with the designated reviewer. A waiting state alone does not identify the reason or grant approval authority.
3. **Check the actual outcome before retrying.** Compare the answer with your original request. For a failed or unexpected result, retain the visible error and the reference. If the action could have changed an external record, check that record first to avoid a duplicate action.
4. **Use the records available to your role.** Continue at **Step 4** below if you can inspect the task. Otherwise, give your organization administrator or application owner the relevant reference, time, redacted error and expected result. They can follow **Steps 1–3** when a resource check or authorized configuration change is needed. Keep credentials and unrelated private content out of the handover.

**Reader path:** visible result → requested input or review → outcome check → available records or owner handover → supported correction → reopen and compare the result.

## Before you begin — administrator resource checks

Use the appropriate organization-management, global Developer or platform-administration role for each area. Identify the organization, Agent, task and time range. If you will change configuration, use an approved test and a way to compare before and after.

**Starting input:** A known task and the resource or failure you want to inspect. **Completion:** A usable result or explained failure linked to the actual resource state and available records.

## Step 1 — Define the scope before inspecting numbers

Open **Org Console**, check **Tenant**, and identify the intended Agent or installation. Set a clear time range wherever the view supports one. Dashboard belongs to Build; organization-management access alone may not expose it.

**Check before continuing:** You are looking at the correct organization and period. Use a concrete task reference rather than a broad total when investigating one result.

## Step 2 — Check model availability and resource settings

Open **Manage → LLM Overrides**. Find the required model and inspect **Health** separately from **Status**. Enabled does not imply Healthy or a successful model call.

For spending, open **Manage → Budgets** and inspect the organization limit and whether it is a platform default or an override. If authorized to change it, save the agreed amount, reload and check persistence. A limit is not spend-to-date. Read [Spending and Budgets](costs-limits-and-audit.md) for the current behavior.

After **Reset to default**, reload and confirm the effective value. If the override remains or an error appears, obtain administrator assistance. Do not rely on a setting to block requests unless its enforcement label says it does. Read the enforcement labels and verify the permitted and rejected request behavior for the intended caller with the budget owner. Saving a setting alone is not proof of enforcement; verify any separately billed provider usage with that provider.

Application and client configuration belongs to its separate authorized administration procedure. Follow the current module guide for the actual controls and required checks.

## Step 3 — Test the effect with the intended caller

After an authorized configuration change, run a small approved task using the identity that will consume the resource. Inspect the output, any denial or failure, and the saved task reference. If testing access removal and restoration, perform and record both separately.

**Check before continuing:** The setting has the intended effect on a real call. A saved toggle or healthy badge is insufficient.

## Step 4 — Reconcile the result and investigate failures

Use the relevant run history, logs, audit and usage views available to your role. Correlate the organization, Agent or instance, time range and task identifier with the actual result. Reopen the result and retain the reference needed for support.

If a record is missing, check permissions, filters and available history before inferring failure. If a retry could create an external change, read the destination first.

**You are done when:** You can explain the outcome using the actual task and the available records. For a successful task, the output meets its original goal; for a failure, the unresolved cause and next action are explicit.

## Detailed operating procedures

[Organization Console](organization-console.md) · [Failed Runs and Logs](run-diagnostics.md) · [Spending and Budgets](costs-limits-and-audit.md) · [Publisher Resource Access](publisher-governance.md).

## Continue your work

Return to the relevant journey with a corrected input, configuration or permission. Keep the task and destination references so the next attempt can be checked for duplicate effects.
## Trace a Portal-to-application access failure

Use these checks in order with the application owner:

1. Confirm the signed-in account and its approved application access.
2. Compare the intended organization with the organization displayed in both the Portal and the application.
3. Identify whether the application rejected the request before a run was created. Keep the redacted error, time and application request reference.
4. For a backend call, verify that the deployed application uses the intended organization's SA and installation. A test console may use different configuration.
5. If a run exists, compare its output with the application's displayed result, then reopen the same saved request.
6. Repeat the affected user path after the supported correction, including fresh sign-in and refresh. Keep the original failed result alongside the successful retry.

Do not change browser storage, inject an organization header or broaden a user's permissions to substitute for the supported access flow. Give support the specific failed boundary.

[Application setup and first use](application-integration.md) · [User access journey](user-journeys.md)

[Back to User Journeys](user-journeys.md)
