# Deploy a Studio workflow and deliver its Chat or API

First [identify the current deployment and page](environment-and-ui.md). The control names below are examples: use the equivalent visible function in this deployment, confirm the selected organization and resource, and stop the affected action if the equivalent cannot be identified.

> **Before you begin:** Check the published workflow as its intended recipient using two different inputs before sharing it. Use the supported authentication for API access. After redeploying or changing availability, reopen the delivery entry and confirm which version users receive.

Make a tested workflow available to its intended users through Studio Chat or a supported API delivery path. Start with [Studio Quick Start](studio-first-workflow.md) and keep the same two test inputs for checking the deployed result.

## Understand what changes when you publish

The editor is where you build and test. A deployment makes a selected workflow version available through a delivery channel. Editing or saving the canvas does not by itself establish that users are running those latest changes.

Studio's deployment dialog provides **General**, **API**, **Chat**, and **Template** tabs. A Chat deployment and a Marketplace agent listing have different distribution paths. Creating a Studio chat link does not mean that the workflow is listed or installed in Marketplace.

## Before deployment

Run the complete-note and missing-deadline examples. Confirm the final output reference and model credential. Remove unused tool actions and choose the intended audience. You need permission to deploy the workflow and configure the selected delivery channel.

For NovaOS-governed dependencies, have the organization administrator confirm the required model, connector grants and Connection for the selected organization before delivery; use [Prepare Models, Connectors and Connections](resource-administration.md). Keep the workflow's actual execution identity and intended consumer access explicit. Owner or Tenant admin status does not by itself grant Studio deployment rights, and a successful administrator configuration does not prove the published workflow can call a resource. Test both the permitted consumer result and an appropriate access denial using separate accounts.

Use the fictional Meeting Notes inputs for your first deployment.

## Deploy the workflow version

1. Open the workflow's deployment control. An already deployed workflow shows **Live** and opens **Deploy Workflow**.
2. In **General**, review the workflow selected for deployment and the available version information.
3. If the workflow has not been deployed, use the deployment action shown for it. For an edited live workflow, use the available update or redeployment action.
4. Wait for the operation to finish and check the resulting live state before configuring or using the consumer channel.

If a deployment fails, retain the error and follow [Troubleshooting](studio-troubleshooting.md).

## Create or update a Chat

Open **Chat** in Deploy Workflow and configure these fields:

*   **URL:** choose a readable, unique path for the chat, such as a team-specific meeting-notes name.
*   **Title:** use a name users understand, such as Meeting Notes Assistant.
*   **Output:** select the final result to show. In the Quick Start, select **Meeting Notes → content**.
*   **Access control:** select the mode appropriate for the approved audience. Available access modes include Public, Password, Email, and SSO. Follow the selected mode's fields; for SSO this includes allowed emails or domains. Public may make the chat accessible outside your organization to anyone with the link, subject to your deployment's actual access rules. Before choosing it, obtain the workflow owner's approval and review the workflow content, accessible resources and data scopes, and possible outputs for external disclosure. Remove secrets and private workflow data; use a restricted mode when public exposure is not approved.
*   **Welcome message:** explain what the user should enter and what the assistant returns.

Copyable welcome message:

```plain
Paste your meeting notes. I will return a summary, action items with owners and due dates, and open questions. Missing information will be marked Not provided.
```

Save with the action offered for the new chat, or **Update** for an existing chat. Use the resulting **Live at** link. Sharing a URL does not grant access that its configured policy denies, and choosing Public makes a different audience decision from choosing restricted access.

## Try the consumer experience

1. Open the Live at link in a separate browser tab using an intended user account.
2. Confirm the title, welcome message, and access behavior.
3. Send the first Meeting Notes sample. Check Maya's and Omar's tasks and dates.
4. Send the missing-deadline sample. Confirm Lina is identified and the date remains Not provided.
5. Confirm the chat displays the selected final output rather than unrelated intermediate data.
6. Reopen the link and check any conversation behavior you intend to rely on. Conversation continuity depends on the channel and memory configuration; do not infer it from a single successful reply.

If the editor works but Chat is empty, first recheck **Output** and the submitted input. If Chat shows older behavior, check the deployed version and whether the latest change was redeployed.

## Use the API delivery path

Open the **API** tab and use the endpoint and request instructions supplied by your deployment. Configure authentication through your organization's approved credential process. Map the required input fields and choose a stable Response structure if another application depends on the result.

Test from the actual consuming application or approved API client. Check authentication, the returned status, the actual business result, and a malformed or missing input. Do not copy another environment's endpoint or include credential values in shared examples.

## Update or stop a deployment

After an edit, rerun the original examples, update the deployment, and test through the same consumer link again. Check Chat settings separately if you changed its title, output, or access configuration.

Use the deployment's **Undeploy** action when you intend to stop live workflow availability. The Chat tab also exposes a separate Delete action for its chat configuration. Consider users and connected triggers before either action; deleting a chat configuration and stopping a workflow deployment affect different objects.

## Hand over to a user

Provide the chat link, access requirements, one sample request, expected result, and the support contact agreed for the deployment. End users do not need the canvas URL to use the published Chat. Explain any required files, connections, or memory behavior for that particular workflow.
