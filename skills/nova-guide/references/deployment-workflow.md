# Publish a version and install it for its caller

Use this reference to deliver a tested **SDK 2.x / A2A** Python Agent. Check
[version compatibility](setup-and-compatibility.md#supported-contract), then prepare
a compatible CLI, A2A manifest, container build and authorized Publisher.
Confirm that the actual handler and caller implement A2A before using these steps.
Check each command against the installed CLI help and the target environment;
CLI syntax alone does not identify an Agent's protocol version.

## Choose the consumption mode

| Manifest value | Intended use |
|---|---|
| `"deployment_target": ["chat"]` | People discover and install through Marketplace |
| `"deployment_target": ["api"]` | An application backend calls an installed Agent |
| `"deployment_target": ["chat", "api"]` | Both consumption paths |

Confirm the supported values and their visibility behavior in the target
environment before publication. A mode intended for application access must not
be treated as an authorization policy. Independently verify who can discover,
install and call the Agent, and what happens to existing installations when a
mode changes. Keep confidential information out of names, descriptions and metadata.

## 1. Check the package and build

Keep application code, manifest, container definition and matched dependencies
together. Exclude credentials and unrelated files from the build context. Prepare
dependency wheels for the container's Python version and architecture rather
than copying a workstation environment.

Activate the project’s SDK environment in the shell where you run the CLI. The publication command also imports the Agent Card emitter on the workstation. Confirm that both the workstation environment and the Dockerfile use the SDK version tested with your Agent. The CLI 2.1.0 Python scaffold may still pin an older TestPyPI release; for this greeting example use the dependencies in [setup and compatibility](setup-and-compatibility.md) and [bundled Python examples](examples.md).

Validate the manifest, build the exact target image, and repeat valid-input,
invalid-skill and correction checks against that artifact. Keep protocol, health
route, port and input/output schemas consistent with the selected example.
Copying fewer source files into an image is packaging hygiene, not encryption.

## 2. Confirm identity and submit

The CLI has its own login and organization context. First follow [hosted CLI
environment and login](cli-environment-and-login.md): create the named profile
if needed, inspect its effective service addresses and client ID, then select the
intended account. Only after the profile exists, set `NOVAOS_ENV` to its approved
name in this shell. Replace `APPROVED_ENV_NAME` and `ORGANIZATION_ID` with the
values supplied by the authorized environment; keep the quotes:

```bash
NOVAOS_ENV="APPROVED_ENV_NAME"
novaos-cli --env "$NOVAOS_ENV" env show --verbose
novaos-cli --env "$NOVAOS_ENV" auth login
novaos-cli --env "$NOVAOS_ENV" auth org list
novaos-cli --env "$NOVAOS_ENV" auth org use "ORGANIZATION_ID"
novaos-cli --env "$NOVAOS_ENV" auth whoami
novaos-cli --env "$NOVAOS_ENV" publisher show
```

Use an organization returned for the account. Match the manifest Publisher to the
authorized Publisher slug. Stop if the destination or identity is wrong.

For an A2A package targeting Linux AMD64, first confirm the installed CLI
supports this publication syntax with `novaos-cli --env "$NOVAOS_ENV" publish --help`:

```bash
docker info
novaos-cli --env "$NOVAOS_ENV" publish manifest.json --platform linux/amd64
```

Use that architecture only when it matches the approved target. Retain the
returned Review ID. Submission does not make the Agent immediately usable.

## 3. Follow review and release availability

```bash
novaos-cli --env "$NOVAOS_ENV" publish-status "REVIEW_ID"
novaos-cli --env "$NOVAOS_ENV" publish-status "REVIEW_ID" --verify
```

Use verification after the release is active. In the authorized Publishes view,
inspect the exact version, review details, notes and scan results. Follow the
eligible reviewer process for the deployment. Developer or Publisher access alone
does not grant approval authority. Correct a rejected package and submit a new
version through the supported process.

## 4. Install for the actual caller

For a person, select the intended organization, locate the approved Marketplace
Agent and check its version. Complete **Install Agent**, then reopen **Installed
Agents** and choose **Open Agent**. Use [installation configuration](installation-configuration.md)
for required fields and Secrets.

For a backend, have an authorized administrator prepare the Service Account's own
installation and provide its Instance ID and resolved version. A personal
installation is not a substitute. Use the controls available to the appropriate
organization or platform role.

## 5. Run and hand over

Submit the agreed input using the intended caller and interface. Inspect its real
output and freshly retrieve the same saved result. Confirm owner, organization,
installed version and any required model or tool outcome. Give the recipient a
sample task and result-retrieval instructions. Use [maintenance](maintenance.md)
for future version changes; publication does not update every installation.

For an Agent whose documented output is a file, inspect the returned artifact
contract rather than assuming the greeting example produces one. If the prepared
exercise returns a PNG `FilePart`, retain its task and returned URI, retrieve that
URI using the same authorized caller, check the MIME type, and compare the full
bytes or checksum with the fixture for that installed version. Send credentials
only to their approved destination. A different file type or missing `FilePart`
requires checking that Agent's contract; it is not a successful PNG check.
