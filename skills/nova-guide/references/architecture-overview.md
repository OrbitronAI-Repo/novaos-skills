# Understand product areas and choose a workflow

> **Before you begin:** Choose Studio or SDK according to the task and delivery needs. Platform catalogs, organization configuration and application execution are separate stages; use the linked operating guide for each stage.

NovaOS helps teams build Agents, make them available to users, and operate them with the resources and access their organization provides. An **Agent** accepts a request, performs a defined task and returns a result. It can use code, an AI model, documents, or tools that interact with other systems.

For the introductory diagrams and glossary, start with [Welcome to NovaOS](company-and-product.md). This page explains the relationships between the main product areas. Follow the linked guides for configuration and examples.
## The main building blocks

| Product area | Purpose and relationship |
| ---| --- |
| Studio | Build a workflow by connecting visual blocks. Studio executes the workflow. Its NovaOS AI Agent block can call an installed code Agent. |
| Python SDK and CLI | Define an Agent's operations in Python, test it and submit a version for publication. The SDK supplies development interfaces; the CLI supports packaging and publication. |
| Developer Portal | Follow published versions and inspect your Agents' operation. Publisher Profile identifies the publisher; Publishes shows release progress; Dashboard opens Agent execution and lifecycle records. See [the SDK journey](manual-guide.md). |
| Marketplace | Discover available Agents and install them for your signed-in user. An installation has an Agent version and its user's configuration. For a backend application, an authorized administrator creates a separate SA-owned installation through Administration. |
| NovaOS Runtime | Run installed code Agents and return their results. A caller starts a run against an installation and checks its progress and output. |
| Models, Knowledge and Connections | Give an Agent the resources its task needs. Models generate or interpret content; Knowledge retrieves document passages; tools perform specific operations. |
| Administration | Platform Admin handles platform-wide setup, review and operations. Org Console → Manage gives the selected organization's Owner or Tenant admin its scoped management controls. Resource access and execution still depend on the actual caller. |

## Organization and authorization boundaries
Separate three responsibilities: **Platform Admin** prepares the platform and shared identity/policy settings; **Org Console → Manage** is for an Owner or Tenant admin of the selected organization; **the builder or caller** uses its own permitted resources and installation. Global Platform Admin does not automatically satisfy the organization-role check. Build and Compliance require global Developer for these administration routes. Before sending an invitation, confirm its complete access scope with the administrator and obtain approval; afterward inspect the resulting grants instead of inferring access from one role label.

In these flows, tenant and organization identify the same selected scope. Publisher relationships, personal connections and Service Account installations retain their separate ownership rules. Preparing a resource does not transfer the administrator's authority to the workflow or Agent.
## Two ways to build, with an optional connection between them
**Visual path**

Task and input → Studio blocks → run the workflow → inspect the result → publish the workflow's supported user experience.

Choose this path when the task can be expressed with the available blocks. In the meeting-notes Quick Start, Start receives notes and the Agent block produces the summary and action items. Read the block's `content` in Output, or select it as the Chat output. This two-block example does not require a Response block. See [Studio Quick Start](studio-first-workflow.md) and [Publish a Workflow](studio-publish-and-deliver.md).

**Code path**

Task and input contract → Python SDK → local test → CLI publication and review → installation for the intended caller → NovaOS Runtime run.

For a person, install through Marketplace. For a backend application, ask an authorized administrator to install the Agent for its Service Account in Administration.

Choose this path when you need to define custom behavior in code. An Agent exposes named operations called **skills**. The Quick Start's `greet` skill belongs to that example Agent; other Agents define their own operations. See [Python Quick Start](build-an-agent.md) and [Publish and Run](deployment-workflow.md).

**Combine the paths**

Studio workflow → NovaOS AI Agent block → installed code Agent → result returned to the workflow.

Use this connection when a visual workflow needs a capability provided by a code Agent. Building a code Agent does not require you to also build a Studio workflow.
## From a definition to a useful result
1. **Build:** describe the task, accepted input and expected output.
2. **Test:** run a valid input, a relevant failure case and a corrected retry.
3. **Make available:** follow the publication route for the chosen build path. A submitted code Agent must complete its release process before users can install it.
4. **Configure access:** select the organization, installation and resources appropriate to the caller.
5. **Run and inspect:** check completion and the actual result. A request being accepted is only the start of execution.
6. **Operate:** investigate failed runs and review access, credentials, versions and usage as needed.

A code Agent **definition** describes the reusable capability. A **version** identifies a particular release. An **installation** is the configured copy available to a user or service account. A **run** is one execution of that installation. Keep these separate when reporting an issue or updating an Agent.
## Resources used during a run
A model can draft a summary. Knowledge can retrieve the passage that supports an answer. A tool can look up a record or carry out an allowed operation in another system. An Agent may combine these capabilities; it does not need all of them.

A **connector** integrates an external system. A **connection** supplies the configured account or credentials for that integration. A **tool** is a specific operation, such as searching records. **MCP** is an interface through which compatible tools can be discovered and called; an MCP server supplies those tools.

Finding an integration in a catalog does not establish that a particular caller can use every operation or connected account. See [Knowledge and Connections](studio-knowledge-and-connections.md) and [Tools and Other Agents](tools-and-approval.md).
## Relate the workflow to a business task
For an illustrative service-request assistant, the Agent could read a request, retrieve the relevant procedure and prepare a response. Creating a ticket would require a suitable configured tool and permission to use it. A drafted response or retrieved procedure is not evidence that the ticket was created.

Start with the existing meeting-notes or greeting exercise to learn the mechanics. Extend it with your own business rules only after the relevant resources and operations are available.
## What your deployment includes
Use the delivery record to identify your assigned environment, platform release, Python SDK and CLI versions, available models and integrations, and supported sign-in route. Optional capabilities and operating limits must match that record.

Continue to [Connect your application](application-integration.md) for application calls and resource boundaries. Use [Deliver and verify an Agent](journey-deliver-and-use.md) to prepare the people who will build, administer and use the solution.
## Related guide
For access problems, use [first access](journey-first-access.md) to check the account, organization and intended role.
