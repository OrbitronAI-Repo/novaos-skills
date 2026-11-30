# Prepare the caller and its permissions

Use this reference to distinguish a user's installation from an application
backend's Service Account. Both must use the intended organization and permitted
resources. A management role, resource grant, declared dependency and issued
token scope answer different access questions.

## First CLI login on a new Mac

Follow [hosted environment and login](cli-environment-and-login.md) after installing the CLI. It explains how to create a missing `staging` configuration, distinguish the IAM service base from an OIDC issuer, inspect effective overrides and verify the signed-in identity. A bare `novaos-cli auth login` can select the default `local` environment on a fresh installation; use an explicitly configured hosted target.

## Human and backend routes

A person uses the supported sign-in and their own allowed installation. A backend
uses its registered Service Account and that account's installation. Browser
login does not supply a Python client's token or sign the CLI in automatically.
Obtain the supported token-acquisition, renewal and result-access procedures from
the application or deployment owner; do not extract browser credentials.

For the documented backend route, valid client credentials obtain a short-lived
access token. Keep the client secret and tokens on the server. Client ID,
Service Account record ID, Organization ID and installed Instance ID are distinct
values. Use the values supplied for the actual account and deployment.

## Check capability access

| Requirement | What to verify |
|---|---|
| Base execution | Correct caller, organization, owned installation and approved execution/read scopes |
| Model | Exact configured model, Agent dependency declaration, caller grant and requested/issued model scope |
| Tool | Actual registered operation/category, connection and permitted data scope |
| Knowledge | Accessible collection, configured retrieval and caller access |
| Memory | Supported operation, intended scope/lifetime and its permission |

A requested scope cannot add a permission the account has not been granted.
Likewise, a broader account role does not guarantee that a narrowly requested
token includes every required scope. After an authorized grant or scope change,
obtain a new token requesting the approved set and repeat the intended operation.

## Handle expiry and authentication failures

An expired access token and an expired service-account secret require different
repairs. Obtain a fresh token with valid client credentials. For `invalid_client`,
verify that the client ID and stored secret belong together and remain valid.
Coordinate secret rotation with the backend owner and follow the displayed
expiry/overlap policy. Use [maintenance](maintenance.md) for the save-and-check steps.

Keep client secrets, bearer tokens, provider keys and cookies out of source,
browser code, commands that expose them, screenshots and support messages. A
successful token response does not establish that the installed Agent can use
its model or tools; run the operation and reopen its result.
