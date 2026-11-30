# Configure an installed Agent and protect its secrets

Use this page when **Install Agent** or **Update Configuration** asks you for settings. The Agent publisher defines the fields for each release. Obtain the values for your environment, organization and intended caller before filling the form.

Start with the installation steps and the explanation of Configuration, Secrets and Policy below. Use the fields and instructions supplied for the selected release; other Agents can have different requirements.

## Start at the installation step

For a person-owned installation, open **Marketplace**, select the approved Agent release and choose **Install Agent**. To review an existing installation, open **Marketplace → Installed Agents → Update Configuration** for the same Agent instance. Confirm the selected organization, Agent version and **Instance ID**, the identifier of this particular installed copy of the Agent.

A **Service Account** is the identity a backend application uses to call NovaOS. For a backend installation, follow [Prepare the backend caller and installation with a Service Account](service-account-handover.md). The delivery team prepares the installation for that identity and provides the supported configuration route. Keep backend credentials and tokens on the server.

Ask the Agent publisher or delivery contact for a configuration handover containing:

1. The target NovaOS environment, organization, Agent release and intended caller; include the existing Instance ID when updating.
2. Every required field, its exact value format, where to obtain it and the person or team responsible for providing it.
3. Any exact model IDs, provider connection and caller permissions required by this Agent.
4. The protected entry method for secrets, the agreed runtime policy and the supported first-task instructions.

If a required value is missing, ask that contact to complete the handover. An installer should not have to infer signing keys, tenant IDs (organization identifiers), model IDs or provider credentials from a field label.

## How many kinds of configuration are there?

There is **no fixed number of possible Agent configurations**. Each Agent release can declare its own keys, required fields, optional fields and defaults. A form with three fields describes that Agent; another Agent may need none, four or more.

At installation level, distinguish **three groups of values**:

*   **Configuration:** ordinary settings and bindings declared by the Agent, such as a model ID, tenant ID, number, switch or selector.
*   **Secrets:** protected values delivered to the Agent runtime, such as a required API key or private signing key. A value can contain JSON and still belong to Secrets when the Agent declares it there.
*   **Policy:** requested runtime controls, such as timeouts, rate limits, concurrency and allowed domains where offered. These are separate from the Agent's functional settings. Ask the delivery team which limits apply effectively in your environment.

Schema-based configuration fields can use **four input types: text, number, boolean and select**. Required and optional fields are shown according to the selected release. **Raw Configuration (JSON)**, when offered under **Advanced Options**, edits the same ordinary configuration object; it is not another secret store. Avoid duplicate or conflicting values between the individual fields and raw JSON.

The policy controls differ by form. Installation Advanced Options provides timeout in seconds, requests per second, requests per minute and concurrency. Update Configuration's Advanced Policy Settings provides timeout in seconds, allowed domains, rate limit in requests per second and concurrency. Use only controls offered in your form and the settings agreed with the delivery team.

A **large language model (LLM)** is the model used for tasks such as generating text. Its selection and access can require settings outside the installation form.

A **saved provider connection** holds the approved credential and connection setup used by integrations that support it. **LLM Overrides** is the organization setting for available model overrides; it does not select the model inside every Agent or grant a caller access. The checklist below identifies where to prepare these settings.

Beyond the installation itself, use this **six-scope checklist** to find the right owner and screen. These scopes can apply together; they are not six mutually exclusive Agent types.

| Configuration scope | Owner and entry point |
| ---| --- |
| Agent instance configuration, secrets and policy | Agent publisher supplies the release-specific instructions and matched values; authorized installer uses Install Agent or Update Configuration. |
| Agent model selection | Agent author or deployment owner supplies exact model IDs and the supported selection method. Some Agents expose installation fields; others select the model in their runtime. |
| Organization model settings | Organization Owner or Tenant admin reviews Org Console → Manage → LLM Overrides for the selected organization. Global model administration requires the appropriate global Developer access. |
| Saved provider or connector connection | Authorized connection owner prepares Org Console → Manage → Connections using the connector's supported setup. The Agent guide must say how it uses that connection. |
| Direct-provider credentials | For an Agent that explicitly supports a direct provider call, its publisher declares the required secret and permitted provider destination; the authorized installer enters the key in the supported Secrets control. |
| Backend caller identity and access | Organization administrator prepares the Service Account and permitted resources; backend developer stores its credentials securely and requests the approved execution scopes. |

See [Prepare Models, Connectors and Connections](resource-administration.md) and [Organization Console — Manage Your Organization](organization-console.md) for those shared settings. The roles above describe responsibilities; your delivery contact should identify the actual owner for your deployment.

### Version-specific secret delivery

In SDK 2.1.0, `ctx.get_secret(name)` reads a secret the platform delivers for the run. If the secret is absent it returns the supplied `default`, or raises an error when no default is supplied. Confirm how your deployment delivers secrets and declare the secret the Agent needs; keep secret values out of ordinary configuration and container images. Operator service settings are not automatically installation-form fields.

## LLM settings: model selection, connection and access

An installation does not have a universal LLM provider or model selector. Fields such as `model`, `temperature` or a provider key apply only when that Agent declares and supports them. Use the Agent's supplied model ID and route; do not assume a blank field selects a working default.

The model-call routes described in [Models, Knowledge and Memory](knowledge-and-models.md) are:

*   **NovaOS LLM Gateway:** the Agent uses its NovaOS execution context and an available model ID. The provider credential is managed behind the Gateway. The administrator confirms the model is enabled and the intended caller has access. A Service Account also needs the approved requested and issued model scopes.
*   **Direct provider call:** only for an Agent whose delivered integration supports it. The Agent uses its declared provider secret and permitted provider endpoint. Provider billing and limits apply. Obtain the exact secret name and model instructions from the publisher.

A **saved provider connection** is a credential and connection setup used by integrations that support it; it is not a universal third model-call route. **LLM Overrides** controls organization settings: Health and enabled Status are separate, and clearing an override restores the organization default. An override does not choose the model inside every Agent or grant every caller access.

For an Agent that supports both written and image output, check the configuration fields and supported models shown for that installed release. Text and image generation may require different capabilities and access. Follow [Configure text and image generation](creative-configuration.md) for the form and result checks.

Keep these values distinct: a **model ID** selects a model; a **provider API key** authenticates a provider account; a **NovaOS execution token** authorizes a NovaOS call; a **Service Account credential** authenticates a backend caller. One does not substitute for another.

## Configure an external connection

For an Agent that connects to another service, obtain the required fields, value formats, approved endpoint and supported authorization procedure from its publisher or deployment owner. Confirm the environment, organization, Agent release, intended caller and installation before making a change. Use only the supported installation form and the approved secure delivery or injection route for protected values; do not copy credentials from another environment or identity.

1. In the intended installation, review each visible required and optional field against the handover. Ask the owner about any missing value or ambiguous field rather than guessing.
2. Enter ordinary settings in their designated controls. Supply secrets only through the protected mechanism; never place them in ordinary configuration, prompts, documents or screenshots.
3. Save once, refresh, and reopen the same installation. Compare non-secret settings with the approved handover. A masked value or saved field confirms neither connectivity nor authorization; do not expose a secret to verify it.
4. Complete the supported user authorization or consent flow when required. As the intended caller, perform a small permitted task and inspect its actual result. Reopen the saved result if the entry supports it.

If saving fails, retain the redacted message and ask the deployment owner to check the field format and supported delivery procedure. If the task fails after a successful save, check the caller's access, connection and destination with the owner before changing credentials.

## Continue the Agent journey

Return to [Publish and Run — Install for the intended caller](deployment-workflow.md) or [Deliver and use an Agent — Step 3](user-journeys.md). Use the delivered first-task input, check the actual outcome and reopen the saved result through the Agent's supported retrieval route.
