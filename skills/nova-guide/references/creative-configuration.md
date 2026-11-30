# Configure an Agent for text and image tasks

Use the installed Agent's configuration form and the instructions supplied for its release. Available fields and model choices vary. Confirm the target environment, organization, installed version and intended caller with the delivery owner before changing settings.

## Prepare the values

Ask the Agent publisher or model administrator for the supported configuration and a small example task. For each field shown, confirm its purpose, whether it is required, the expected value format and who supplies it. In particular:

- **Text generation:** choose an approved model that supports the requested text task, if the form offers a text model field.
- **Image generation:** choose an approved model and output mode supported by the Agent, if the form offers an image model field. Text availability does not establish image availability.
- **Identity and scope:** where the form requests an organization, account or installation identifier, use the verified value for this installation and intended caller. Display names and email addresses may not be identifiers. Editing a value does not itself grant access.
- **Provider connection or secret:** use the approved connection and protected entry or injection method specified for this Agent. Do not put credentials in prompts, ordinary settings, shared documents or screenshots.
- **Optional policy:** preserve existing timeout, domain, rate and concurrency settings unless an authorized change is needed. Ask the administrator which controls apply to the actual execution path.

Obtain the exact supported model values and confirm that the intended caller can use them. Do not assume a blank field supplies a working default or that a similarly named model has the required output capability. See [Prepare Models, Connectors and Connections](resource-administration.md).

## Save and verify

1. Open the supplied application entry or the intended installed Agent's configuration control. Confirm the organization, Agent and installed version; make sure you are editing the intended installation.
2. Record the current non-secret values, then change only the approved fields. Keep protected values masked and use the supported secure control where a change is required.
3. Save once and inspect the result. Refresh and reopen the same installation; compare its visible settings with the approved values. A masked secret or a readiness label alone does not establish that generation will work.
4. As the intended caller, run the supplied small text task and inspect the returned content. If image generation is in scope, run its separate sample and confirm that the returned image opens in the intended application.
5. Reopen the saved result when the application supports it, and compare it with the output just reviewed. If the entry does not retain results, follow the owner's instructions for keeping the output.

A working text result does not verify image generation or display. Saving configuration does not by itself connect an application or grant the caller access.

## If a step fails

- **Fields are missing or unclear:** ask the Agent publisher for the release-specific setup instructions and supported configuration route.
- **Values do not persist:** confirm the selected installation and inspect the save message. Report the field and a redacted error; do not repeatedly submit a secret.
- **Access or model error:** ask the administrator to check model availability, connection and intended caller permissions. Change credentials only through the owner's supported procedure.
- **Text works but the image does not:** inspect the image operation and its output separately. Provide support with the operation, time, run reference and redacted message, without credentials.

Continue with [Agent Version Management](release-and-version-management.md) or [Diagnose Runs and Logs](run-diagnostics.md) when needed.
