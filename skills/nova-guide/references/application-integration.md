# Connect an application and verify its actual caller

## Start here: connect application setup with first user access

Use this page as the shared route between the [User Journey Guide](user-journeys.md) and the detailed administration and integration procedures. The journey guide explains who acts next and what result to check; the task guides explain the exact controls and inputs.

Two preparations must meet in the same application: a person must be allowed to enter and do their work, and the application's calling identity must be allowed to use the required NovaOS resources.

### Choose the sign-in and calling paths

| Your application | Prepare the person's access | Prepare the application's call |
| ---| ---| --- |
| Uses NovaOS sign-in | Confirm the supported application entry and return destination with the application owner. Prepare the exact user's sign-in route, organization membership and required application access. | Use the supported user-authenticated integration, or a backend Service Account where that is the application's design. |
| Uses its own sign-in and calls NovaOS from its backend | The application owner creates or invites users through that application's supported procedure and assigns its business permissions. | Follow the backend Service Account guide. An SA does not create human accounts or provide their login session. |
| Uses company SSO through NovaOS | Company IT and the platform contact prepare the approved company connection; then complete the NovaOS/application access path above. | Prepare the actual caller separately. Company authentication does not grant an Agent installation to a backend. |

Company SSO setup and an application using NovaOS sign-in are different connections. The [Enterprise SSO guide](enterprise-sso.md) covers the company's identity provider. Confirm application registration, its approved return address and organization handling with the application owner before directing users to it.

### Follow one application through six handovers

1. **Agree the application and organization.** The application owner supplies the entry URL, sign-in route, intended organization, business role and one small task with an expected result. Confirm whether users enter from NovaOS or from the application's own address. If the entry or role-assignment control is unavailable, obtain the supported procedure for that deployment before inviting users.
2. **Prepare the organization and sign-in.** Reuse the correct organization or follow [Organization Onboarding](organization-onboarding.md). Configure company SSO only if required. The administrator confirms the account's supported sign-in route; selecting a provider or enabling registration is not a completed login.
3. **Prepare the person.** Follow [User Onboarding](user-onboarding.md) for an existing account. For a new account, agree the supported invitation, approved self-registration or administrator-assisted route first. Confirm delivery and acceptance where relevant. Review organization, global and application permissions separately; an ordinary application user does not automatically need Developer access. Review the invitation guide's additional-access behavior before sending.
4. **Prepare the actual caller.** If the application uses a backend SA, follow [Connect Your Application with a Service Account](service-account-handover.md) through the intended account, installation and a retrieved result. The backend owner checks its deployed configuration. If the integration uses the person's identity, confirm its supported user-authenticated route and resource access with the application owner.
5. **Enter the real application.** The intended user follows [Get access and use your application](user-journeys.md), signs in in their own session and opens the supplied application entry. Check the organization again inside the application. An organization selected in the Portal does not establish that the application received the same context.
6. **Complete and reopen one task.** Submit the agreed input from the application itself, inspect its useful result and reopen the same saved request or conversation. Have the application owner verify one approved out-of-scope case. For backend execution, correlate the application request with the intended organization's SA-owned installation and run.

**Handover is complete when:** the intended person can enter the intended application, work in the correct organization, obtain the agreed result and retrieve it again. A successful sign-in, saved membership, active SA or direct backend test is one checkpoint in that sequence.

### When access stops between the Portal and the application

| Observation | Next check |
| ---| --- |
| Sign-in succeeds but the application or organization is missing | Confirm the exact account, application entitlement and organization assignment with the administrator. |
| The Portal shows the right organization but the application shows another | Stop the business task. Use the application's supported organization selector, or ask its owner to correct the assigned entry/context when no selector is available. Repeat after refresh and fresh sign-in. |
| A backend test works but the application fails | Check the real application's session, organization, backend configuration and request ownership. Repeat the same small input through the deployed application. |
| A request fails before any run is created | Investigate the application's access and organization handling first. Do not assume an Agent executed. |
| A streaming conversation fails | Retain the redacted error and task context. Resume only after the same user reaches the intended organization, receives a useful answer and reopens the conversation after refresh. A separate backend test does not complete that journey. |
| A run finishes without the requested output | Inspect the output and downstream failure, then follow the relevant recovery procedure. |

Supply the application URL, organization, task time, request reference and a redacted error to support. Keep credentials out of the handover. Use [Keep work usable and traceable](run-diagnostics.md) for investigation and the [Deployment Readiness and Handover Checklist](deployment-readiness.md) for the delivery record.

## Integration reference: backend Service Account architecture

> **Before you begin:** Keep Service Account credentials in your backend and separate each application user's access. Validate the intended Agent installation and returned business output before exposing the integration to users.

[Architecture overview](architecture-overview.md) / Application Integration Architecture

Understand how your application connects to NovaOS, which identity runs an Agent, and where request data goes. After reading this page, you should be able to identify the components your team owns, the access an administrator must prepare, and the path from a user request to an Agent result.
## Who this page is for
*   **Customer technical leads:** agree the application boundary and integration responsibilities.
*   **Application and backend developers:** choose the calling identity and design request, result and error handling.
*   **Administrators and security reviewers:** prepare account access and review the models, documents and connected systems used by the application.

**Scope:** a customer website, mobile application or backend service calling an installed code Agent in its assigned NovaOS environment. The diagrams focus on the backend Service Account path. The next section contrasts that path with a person using NovaOS directly.

This is a logical integration view. Physical deployment, processing regions, retention and operating limits are defined by your deployment agreement. For building an Agent or a Studio workflow, start with the [product architecture overview](architecture-overview.md).
## 1\. See how the systems connect


A **Service Account (SA)** is a non-human identity for a backend service. An **installation** is the configured Agent version assigned to its caller. A **run** is one execution of that installation.

Your backend retains the SA secret and access token, checks each user's permissions and associates each Run ID with the correct application user. NovaOS checks the calling account's access to its organization and installation. When several people share one SA through your application, your backend remains responsible for distinguishing their requests.
## 2\. Choose the calling identity
**A person using NovaOS directly:** the person signs in through the configured login method and uses the products and Agent installations available to their organization membership and role. A user-owned installation is used through the supported user-authenticated route. See [Sign In and Choose Your Organization](sign-in-and-organization.md).

**Your application backend:** an authorized administrator provisions an SA and installs the required Agent for that account. The backend obtains an SA access token and calls that SA-owned installation. The frontend uses your application's own user session. See [Connect Your Application — Service Accounts](service-account-handover.md).

The installation must belong to the intended caller. Agent development and publication prepare the capability; account access and installation make it usable by that caller.
### Keep administrative and execution authority separate
Selecting an organization or signing in again does not give a backend Service Account the human administrator's roles. The backend uses its own credential and organization/installation scope. For resource changes, verify the saved setting as the administrator, then test its effect with the intended caller. Repeat after revoking the designated access.
## 3\. Follow one request


1. The user submits a task through your application.
2. Your backend checks the user's permissions and input, and obtains or reuses a valid SA token.
3. The backend starts a run for the permitted installation and saves the returned Run ID with the application request and its owner.
4. The installed Agent performs its task, using prepared models, documents or tools when required.
5. The backend reads the existing run's status and output. An accepted request is still in progress until its execution reaches the appropriate state.
6. The frontend shows the result, a failure or a request for further input.

If the Agent waits for user input, show the prompt to the correct user and continue the same run through the supported interface. A reply does not replace any separate approval required for a protected action. If the caller times out, inspect the existing run before submitting another request.

Implement the application's request and result routes on its backend: authenticate
the user, validate input and business permission, choose the permitted installation
server-side, and bind the returned run to that user and organization. On every
read or continuation, check ownership again; possession of a Run ID is not
authorization. Show running, waiting, failure, cancellation and completion as
distinct states, and render returned text as text rather than unsanitized HTML.
Use the application's session and CSRF protections for its routes.

For the runnable example and exact API calls, follow [Connect Your Application — Service Accounts](service-account-handover.md). A result from a local SDK example does not establish that this application integration has been deployed.
## 4\. Understand what data is used

| Destination | Information used | Customer decision |
| ---| ---| --- |
| Model | Prompt and selected task context. | Select an approved provider and decide which business data may be included. |
| Knowledge | Documents prepared for search, the search question and retrieved passages. | Choose the permitted collection and complete ingestion and indexing before retrieval. |
| Connected system | Arguments sent to a tool through its configured connection. | Prepare the account, permissions and any required approval for the operation. |
| Run and operational records | Available status, output, diagnostic and usage information. | Agree who can inspect these records and the deployment's retention settings. |

The Agent may use only some of these resources. Retrieval returns relevant passages; a separate answer-generation step can use those passages. A tool that writes to another system also needs the appropriate connection and authorization. See [Knowledge and Connections](studio-knowledge-and-connections.md).
## 5\. Prepare the integration together
*   **Application team:** owns the frontend/backend, user authorization, secure credential storage, request ownership and failure handling.
*   **Organization administrator:** an Owner or Tenant admin prepares the organization's permitted resources and Service Accounts through Org Console → Manage. Account creation and resource configuration do not establish a working installation or an authorized runtime call.
*   **Platform/identity administrator:** prepares supported sign-in, shared policy and platform-only review/installation operations required by the deployment. A global role does not automatically authorize the organization-management surface.
*   **Builder and execution owner:** configure the approved Agent, confirm the actual caller's installation and grants, and prove a permitted business call plus a designated out-of-scope denial.
*   **Business and delivery owners:** agree allowed data and actions, delivered versions, providers, processing locations, retention, operating limits and the support route.

Continue with [Service Account setup and a runnable call](service-account-handover.md), [Developer logs and troubleshooting](run-diagnostics.md), or [Deployment Readiness and Handover Checklist](deployment-readiness.md).

## Check user and organization isolation with owned fixtures

Prepare two authorized synthetic users and two synthetic organizations through the agreed test owner. User A creates a test request; User B must not read or continue that request unless the application's explicit sharing policy permits it. Repeat across the organization boundary, including direct backend read/continue calls and a stale session after revocation. Check that a denial returns no protected result and causes no side effect. Do not use unrelated users' real records. These are required scenarios to execute in the target application, not evidence that this package has tested its tenant isolation.
