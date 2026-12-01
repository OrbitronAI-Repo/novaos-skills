# Configure a hosted CLI environment and sign in

Use this procedure after the [environment preflight and CLI installation](setup-and-compatibility.md). It covers a fresh workstation and recovery from an incorrect IAM address. Commands target CLI **2.1.0**; check `novaos-cli version` first. The SDK, this skill and the CLI are separate installations.

## Obtain the deployment values

A fresh CLI has the built-in `local` environment only. A name such as `staging` does not discover a hosted service: create that named configuration before using it. Obtain these non-secret configuration values through the deployment owner's approved handover:

| Value | Meaning |
|---|---|
| Environment name | Your local label for the intended deployment, such as `staging` |
| API base | The approved base used to derive service addresses; the owner must confirm whether individual overrides are needed |
| IAM base | The identity service base accepted by this CLI's `--iam-url` option |
| CLI OAuth client ID | The registered client for CLI browser sign-in; this is not a client secret or a backend Service Account ID |

Do not infer these values from the product UI URL. Use any additional URL overrides supplied by the owner; do not assume that one example API base fits every installation.

## Distinguish the IAM base from the OIDC issuer

The CLI constructs the sign-in endpoints from the IAM base. **Do not pass an OIDC issuer ending in `/oidc` as `--iam-url`: the CLI would append the OIDC path again.** For a deployment hosted at the origin, the distinction is:

| Illustrative value only | Use |
|---|---|
| `https://identity.example.test` | IAM base, if confirmed for that deployment |
| `https://identity.example.test/oidc` | OIDC issuer; not the IAM base in this example |

These reserved example domains are not live services. Use the owner-confirmed HTTPS base without a trailing slash, query, fragment or embedded credentials. Confirm its hostname against the approved handover before entering credentials; an untrusted sign-in host must not be used. Retain any owner-confirmed base prefix instead of blindly removing every path segment. The discovery configuration can help the owner confirm the relationship between the issuer and sign-in endpoints; copying its `issuer` field into `--iam-url` is not sufficient verification.

## Create the environment before login

First inspect existing names:

```sh
novaos-cli version
novaos-cli env list
```

If `staging` already exists, inspect it with `novaos-cli --env staging env show --verbose` before changing anything. **`env add` replaces the complete entry with the same name.** Preserve all required service overrides; never use the short new-environment example to reset an existing customized entry.

For a new `staging` entry, replace every angle-bracket placeholder below with the approved value, keeping the quotes. Place global options before `env add`:

```sh
novaos-cli \
  --iam-url '<APPROVED_IAM_BASE>' \
  --client-id '<REGISTERED_CLI_CLIENT_ID>' \
  env add staging \
  --api-base '<APPROVED_API_BASE>' \
  --service-environment staging
```

The client ID is required. If the owner supplied individual service overrides, include them as global options in this same command, using the names shown by `novaos-cli --help`. Do not put a client secret, password or token into these arguments.

Now inspect the resolved configuration **before opening a login window**:

```sh
novaos-cli --env staging env show --verbose
```

Confirm the intended environment, IAM base, client ID and each service address against the approved handover. Treat the displayed addresses as local configuration information; redact private hostnames before sharing output. A successful `env add` or `env show` only proves local configuration, not server availability.

## Resolve overrides, then sign in

For a configuration value, precedence is **command-line flag, then environment variable, then the saved environment entry**. In particular, `NOVAOS_IAM_URL` can override the saved IAM base. `env show --verbose` identifies each value's source. If a stale override wins, correct or remove only that setting in the current shell or its owning configuration, then repeat the inspection. Saving a corrected profile does not override a still-active environment variable. Environment selection also has precedence: explicit `--env`, then `NOVAOS_ENV`, then the saved default. If relying on `env use`, run `novaos-cli env show --verbose` without `--env` to verify which environment a later unqualified command would select.

After the inspection matches, optionally select the default environment and sign in explicitly to the intended target:

```sh
novaos-cli env use staging
novaos-cli --env staging auth login
novaos-cli --env staging auth whoami
```

Complete the browser sign-in using the intended account. Confirm the identity locally; do not paste identity output, the authorization URL, tokens or cookies into a shared document. Selecting an environment does not itself authenticate an account or establish its permissions. The CLI reuses stored sign-in credentials; `auth whoami` alone does not prove authentication to a newly selected target. When changing identity service or CLI client, sign in again for that target, then verify the account, organization and permitted target operation. If the browser does not open, follow the CLI's displayed sign-in instruction locally; do not share its authorization link.

## Recover from common first-run failures

| Observation | Next action |
|---|---|
| Unknown `staging` environment | Obtain the approved values and create the named configuration before login |
| Missing client ID during `env add` | Obtain the registered CLI client ID; a product UI address cannot replace it |
| Login address contains a repeated OIDC path | Recheck the effective IAM base and its source; replace the issuer value with the owner-confirmed service base, then start a new login attempt |
| Correct saved profile, but login still uses an old address | Inspect flags and `NOVAOS_IAM_URL` through `env show --verbose`; repair the winning override and inspect again |
| Invalid client or redirect rejected | Confirm the CLI client registration, selected deployment and supported browser callback with the owner; do not substitute a backend client secret |
| Window opens but login fails or times out | Check that the target and its sign-in service are reachable through the approved network, complete the current browser flow, then verify identity; do not disable certificate checks |
| Identity is correct but Publisher or organization access is absent | Ask the organization owner to confirm membership, Publisher association and permission to publish. Verify the selected identity again before submission. |

For the issuer mistake, correct the actual source of the value first, repeat `env show --verbose`, then run `auth login` again. Do not keep retrying the window opened with the old address. Record only a redacted error category and the CLI version for support.

## Confirm completion

The profile exists, the effective configuration matches the assigned deployment, browser sign-in completes and `auth whoami` identifies the intended account. Verify organization membership and the permission for the next action separately. This guide contains no credentials and no claim that a hosted login has been tested for the reader's environment.

Command behavior is based on the [public CLI 2.1.0 source](https://github.com/OrbitronAI-Repo/novaos-cli/tree/v2.1.0). Recheck the selected release's help and deployment handover when either changes.
