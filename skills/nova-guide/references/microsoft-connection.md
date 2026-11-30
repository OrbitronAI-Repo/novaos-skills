# Connect Microsoft services with the correct user and resource scope

Use the connection entry supplied for your application and deployment. Ask the application owner which Microsoft services are enabled, which client and account to use, and which resources the task requires. A connection to one service does not imply access to every service or resource.

## Prepare the connection

1. Sign in with your own authorized application account and select the intended organization. Confirm the Microsoft account and tenant you intend to connect.
2. Open the supported connector or connection control. If it is missing or the setup asks for an unfamiliar callback or configuration value, ask the application owner for the approved instructions; do not guess an address or copy another user's session.
3. Review the requested permissions and begin with the minimum read access needed for the task. Complete the provider's sign-in and consent flow in the supported application. If tenant-administrator consent is required, ask the authorized Microsoft administrator to review the requested permissions.
4. Return to the application and reopen connection status as the same user in the same organization. Check that the displayed account matches the intended Microsoft identity when the interface provides it.

Application sign-in and Microsoft consent are separate steps. An account name or a connected label alone does not establish access to a particular file, mailbox or other resource. Do not share credentials or reuse another person's connection to bypass a denial.

## Verify a small permitted task

Use the supported interface to discover the operations available to your account. Start with an owned synthetic item and a permitted read; compare the returned contents and resource with the source, then reopen the result when the application supports it. An identity check alone does not prove that a file or mailbox is accessible.

If a task needs a write, first confirm that the user, operation and destination are authorized and that any required human decision is complete. After the write, independently reopen the destination and compare it with the intended change. If the result is uncertain, inspect the existing task and destination before retrying to avoid a duplicate effect.

## Recover or disconnect

| Situation | Action |
| --- | --- |
| Authorization expired or was revoked | Reconnect using the supported flow as the intended user and review the permissions again. |
| The wrong account or organization is shown | Stop, select the intended context and follow the supported account-switch or reconnect procedure. Ask the owner if the available controls are unclear. |
| Identity is correct but a resource is denied | Check the specific permitted operation, resource sharing and consent with the resource owner. Request only the missing approved access. |
| Consent requires administrator approval | Give the tenant administrator the requested permissions and redacted message. Resume the user's flow after a decision. |
| A write or response times out | Inspect the task and destination first. Retry only through the supported recovery procedure when duplicate effects are excluded. |

Cancel a pending connection through the supported control when you do not wish to continue. Disconnecting an application connection may not revoke consent at the provider; if revocation is required, follow the provider's supported consent-management procedure. Verify the resulting access using authorized accounts and owned synthetic resources. Keep credentials, private content and personal identifiers out of support messages.
