# Deliver an Agent and use it as the intended recipient

First [identify the current deployment and page](environment-and-ui.md). The control names below are examples: use the equivalent visible function in this deployment, confirm the selected organization and resource, and stop the affected action if the equivalent cannot be identified.

## Using an Agent supplied to you?

For an already-installed Agent, open **Marketplace → Installed Agents**, confirm the organization, Agent and version, then choose **Open Agent** and continue at **Step 4**. The build and publishing steps below are for the delivery team.

Before your first task, obtain [the first-task handover details](user-journeys.md): a sample input, expected result, retrieval instructions and support contact. If you received a business application or Studio Chat link instead, follow the instructions for that entry.
## The outcome you want

**Goal:** Turn a tested Agent into a version that the intended person or application can use. The value is a traceable handover: users know what to open, and the builder can identify the version behind the result.

**Scenario:** A developer delivers a research assistant. An authorized reviewer processes its release; a colleague installs the approved version and completes an agreed question.

## Start from your current situation

*   **I want to use an Agent that is already installed.** Open **Marketplace → Installed Agents**, check the organization, Agent and version, choose **Open Agent**, then continue at **Step 4**.
*   **I need to install an approved Agent.** If you have the required access, start at **Step 3**. If installation is unavailable to your role, ask your organization administrator or the person delivering the Agent to prepare access.
*   **I am delivering an Agent or connecting an application.** Start at **Step 1**, then follow the caller-specific installation and handover steps.

## Before you begin

The builder needs a locally tested Agent, the environment prepared in [Install SDK and CLI](setup-and-compatibility.md), publishing access, an appropriate Publisher and the applicable review process. The consumer needs access to the intended organization and installation. Prepare a small input and a recognizable expected result.

For a backend delivery, complete the [capability and permission preparation in the Service Account guide](service-account-handover.md). Hand over the exact skill, required model ID, tool/resource access and expected result. Match the Agent's installed declarations and configuration with the SA's effective grants and requested token scopes. A greeting-only example does not test model, Knowledge, Memory or tool access.

**Starting input:** An Agent package, intended caller and sample task. **Completion:** The caller retrieves a usable result from the intended installed version.

## Step 1 — Choose the caller and test the Agent

Define the skill, its input and expected output. Start the actual A2A runtime and inspect its Agent Card. Follow [SDK Quick Start](examples.md) for a small local greeting example.

Choose the distribution mode before publishing:

*   **Marketplace / Chat:** People discover and install the Agent. The manifest uses `deployment_target: ["chat"]`.
*   **API-only:** An application backend calls a Service Account-owned installation. The manifest uses `deployment_target: ["api"]`; the Agent is excluded from ordinary Available Agents discovery.
*   **Both:** `deployment_target: ["chat", "api"]` includes the Chat discovery path.

These modes are distribution choices. Installation ownership and authorization still determine who can execute an Agent. API-only is not an organization-private access policy.

If the builder has no Publisher or publishing access, follow [Publisher access](publisher-access.md) and have the appropriate owner prepare the authorized Publisher association before attempting publication.

## Step 2 — Publish and complete the release review

Follow [Publish and Run](deployment-workflow.md) to validate and publish the package. In the authorized **Publishes** view, inspect the submitted version, review state and any feedback. An authorized reviewer handles approval or activation; Developer visibility alone does not grant those powers.

**Check before continuing:** The intended version is approved and available for its chosen caller path. A local run, publication record and release approval are separate checkpoints.

## Step 3 — Install the version for the intended caller

For Chat, locate the approved Agent under **Marketplace → Available Agents**, install the intended version, and open **Installed Agents**. Check the organization, Agent name and version before choosing **Open Agent**. Before completing installation, follow the [Agent Installation Configuration guide](installation-configuration.md) for required fields, model selections and secrets, including who provides them and how to obtain and enter each value.

For API-only use, use the approved release and the intended Service Account. An authorized platform administrator can locate the Agent in **Admin → Agent Catalog** and prepare its installation through **the platform operator's authorized management interface**. Use **Org Console → Manage → Service Accounts** only when the required installation controls are available to your organization role. Read back the installation's Instance ID and resolved version for the backend integration. Keep execution credentials on the backend. Follow [Connect Your Application — Service Accounts](service-account-handover.md) for the exact supported contract.

Before the first task, verify the account's effective permissions and obtain a token that requests the permissions your administrator approved. Running the Agent and using a Gateway model are separate permissions, so confirm the exact model configured in the installed Agent is permitted for the caller. Obtain a new token after changing permissions.

For direct A2A, the public Python `Client.send_message` uses a `skill_id` argument. Hosted application and Service Account calls have separate contracts: follow the public SDK calling guide or obtain the provider-approved Service Account contract. Use the [caller guidance in Publish and Run](deployment-workflow.md); do not copy one interface's fields into another.

## Step 4 — Run the agreed task and read it back

**If you are using an installed Agent:** use the sample task and expected result supplied by the person or team delivering it. Submit that input in the opened Agent, inspect the actual answer and confirm its retention behavior. If it retains results, reopen the same saved request or conversation; otherwise use the delivery owner's supported separate-copy procedure and distinguish that copy from platform-retained state. If no sample was supplied, ask that team for one that this Agent supports.
For a concrete research question, follow [Journey 3 — Research with external Agents](journey-external-research.md) only when the delivery team has provided the configured research Agent described there. Its sample prompt does not apply to every Agent.
**If you are connecting a backend application:** send the agreed task through its documented service interface using the intended Service Account. Save the Run ID with the application request. After completion, use the same account and organization to fetch that saved run again and compare its Instance ID, final status and actual output with the agreed task. An administrator's successful call does not replace this caller check. Continue with the application-user handover below.

For a release implementing the [Gateway model example](knowledge-and-models.md), send `Maya will send the agenda.` to `find-owner` and check that it identifies `Maya`. Use this sample only for that implemented skill. A backend variable naming an expected model does not configure the hosted Agent's model.

**You are done when:** The caller, organization, installed version and output match the handover. A successful task should contain the requested business result, not merely a completed status with a downstream error.

## If the journey stops

For an API-only publication, absence from Available Agents is expected; inspect the authorized Developer or Admin management view. If the installation cannot run, check its owner, version, authorization and required resources before reinstalling. Do not assume that changing distribution mode removes earlier installations or conversations.

Keep the initial failed request and redacted error. If the client timed out, inspect its existing Run ID before submitting again. A corrected terminal failure is a new logical request with its own request key and Run ID; retry an uncertain submission with its original key. After repairing model or tool permissions, reissue the token with the approved scopes and repeat the same task as the intended caller. Compare the fresh saved result with the original failure before completing the handover.

## Continue your work

Choose [Journey 3](journey-external-research.md) when your research Agent is configured for external specialists. [Journey 4](journey-known-document.md) is a separate document-answer exercise in Studio; follow its access and preparation checklist before using it. If you received a published Studio Chat link or business application entry, follow its own task instructions. Use [Journey 6](journey-reopen-result.md) to trace a failed or unexpected result.
## Complete the application user's handover

For a backend integration, follow the successful direct call with a task sent from the deployed application's own interface. Use an intended business user's session and the same agreed input. Check the organization inside the application, the backend's intended caller and installation, the visible business result and the saved request.

Keep this check distinct from the direct SA test. If no run is created, inspect application authentication and organization handling before attributing the failure to the Agent. If a run exists, compare its actual output with what the application displayed.

Complete [Journey 1 — Get access and use your application](journey-first-access.md) and the [shared application setup route](application-integration.md) before handing the application to users.

[Back to User Journeys](user-journeys.md)

## Optional arithmetic example with a prepared Agent

Use this only when the delivery team has supplied an installed practice Agent whose handover says it accepts this invoice input and skill. The payload is a simple arithmetic reference, not a universal Agent prompt contract. If the Agent's documented schema differs, use its supplied sample instead.

Generate a synthetic 50-line payload:

```bash
python3 -c 'import json; print(json.dumps({"invoice_id":"sample-invoice","lines":[{"quantity":"1","unit_price":"1.00"}]*50,"tax_rate":"0.10"}))'
```

Open the handed-over installation, confirm its organization, Agent and version, and select the documented skill if required. Submit the payload, retain the conversation or execution identifier shown to your caller, inspect the answer, then reopen the same saved conversation and compare its values. For this input, the arithmetic reference is subtotal `50.00`, tax `5.00` and total `55.00`; this calculation does not guarantee that an Agent accepts the schema or returns those values. This example does not cover invoice extraction, payment approval or every Agent's prompt contract.
