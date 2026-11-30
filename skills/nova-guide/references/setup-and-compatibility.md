# Prepare the SDK, CLI and delivery environment

This skill supports deployment from a **macOS workstation only**. On another workstation operating system, stop the deployment workflow and obtain a supported Mac; you may still read the concepts and reference material. This is the support scope of this skill, not a claim that the SDK or CLI technically runs only on macOS. The workstation is where you prepare the project and run tools; the hosted NovaOS target is a separate environment with its own runtime architecture, permissions and compatibility requirements.

The SDK is a Python package; the CLI is separate. Browsing Marketplace or Studio does not require the Python SDK. Installing either tool does not grant hosted access or authorize deployment.

## Supported contract

This package uses the public Python SDK 2.x and A2A. Every Agent needs a manifest, and its handler, caller and declared protocol must match. Installing a package or changing a protocol label does not convert incompatible code.

Check [public versioning and support](https://orbitronai-repo.github.io/novaos-agent-sdk/versioning-and-support/) and the source matching the selected SDK/CLI versions. If an existing project uses another interface, keep it separate and obtain the current supported migration guidance before using this package's execution steps. The SDK, CLI and hosted platform have separate versions; a matching major number does not establish compatibility.

## Preflight before installation

First run the [read-only Mac preflight](start-here.md#first-action-inspect-the-environment)
from the extracted skill folder. Resolve any required `blocked` result before continuing with dependent setup;
for missing Python, use the recovery in step 2. A `ready_for_setup` result only
means setup can begin. Then
check the requirements below for your chosen route.

1. Confirm that the workstation is a Mac and identify its architecture in Terminal:

   ```bash
   sw_vers
   uname -m
   ```

   If the workstation is not macOS or the chosen CLI release does not support its architecture, stop deployment and obtain a supported workstation or compatible approved release. Do not infer hosted target architecture from this output.
2. For Python Agent development, check `python3 --version` and `python3 -m pip --version`. The public SDK requires **Python 3.12 or newer**. If Python or pip is missing or too old, obtain an approved compatible Python from the [official macOS downloads](https://www.python.org/downloads/macos/) or ask your device administrator. After installation, repeat the read-only preflight and version checks. Choose a dedicated project environment; do not modify an unrelated system environment.
3. If scaffolding or publication requires the CLI, check `novaos-cli --help` if already installed. If absent, select an approved distribution from the [official CLI repository](https://github.com/OrbitronAI-Repo/novaos-cli). Homebrew is one option, not a prerequisite for every route; its npm option needs Node.js 18 or newer. Check the selected release's macOS architecture and requirements before installing.
4. For the container/image publication route only, check that the Docker client exists (`docker --version`) and that its daemon is running and reachable (`docker info`). A client version alone does not show that the daemon is ready. Inspect the selected Docker context first; query a remote builder only with its separate authorization. The bundled preflight script checks local endpoints only. Confirm BuildKit and the target architecture supported by the chosen build and deployment route. If a prerequisite is unavailable, resolve it before that route; ordinary SDK installation and reading guidance do not require Docker.
5. For hosted work, identify the assigned environment, organization, publishing access, intended caller, installation ownership and review process through an authorized handover. Verify target runtime compatibility separately from the workstation. Keep credentials in protected configuration; do not copy them into examples or shared files.

Review the [SDK repository](https://github.com/OrbitronAI-Repo/novaos-agent-sdk), [SDK documentation](https://orbitronai-repo.github.io/novaos-agent-sdk/), [CLI repository](https://github.com/OrbitronAI-Repo/novaos-cli) and [skills repository](https://github.com/OrbitronAI-Repo/novaos-skills) for the selected versions before version-sensitive work.

## Install and check the SDK

A virtual environment is a folder holding this project's Python packages,
separate from other projects. After the preflight passes and `python3 --version`
shows an approved Python 3.12 or newer, use Finder to choose a location for a
new project folder outside the extracted skill folder. Open a terminal at that
location using your editor's integrated terminal or Finder's “New Terminal at
Folder” service if enabled. Run these commands one at a time:

```sh
mkdir novaos-project
```

If that name already exists, choose a different new name and use it in the next
command; do not reuse or overwrite an unrelated project. Then enter the new
folder and create and activate its environment:

```sh
cd novaos-project
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip --version
```

If you chose another name, substitute it for `novaos-project` in the `cd`
command. Stop if any command fails or the displayed Python version is below
3.12. Activation applies to this terminal session; in a new terminal opened at
the project folder, run `source .venv/bin/activate` again. See the official
[Python virtual environments guide](https://docs.python.org/3/library/venv.html).
To leave the environment later, run `deactivate`.

Now install the SDK in the active environment:

```bash
python -m pip --isolated install --index-url https://pypi.org/simple/ "novaos-agent-sdk==2.1.0"
python -c 'import importlib.metadata as m; from novaos_client_sdk import AgentBuilder, Client; print(m.version("novaos-agent-sdk"))'
python -m pip check
```

The import check should print `2.1.0`; `pip check` reports whether installed dependencies are compatible. These checks do not prove hosted access. The public package and local greeting example require no NovaOS account or model key; hosted work requires the assigned environment and permissions. The distribution is `novaos-agent-sdk`, imported as `novaos_client_sdk`. Record the resolved SDK version in the project lockfile and use matching examples and dependencies. Confirm target support before hosted publication. A FastAPI-served Agent also needs its matching framework and ASGI server dependencies; a client that only calls an existing Agent does not need that server setup. Install optional dependencies in the same project environment and retain a dependency lock or complete approved bundle.

## Install and check the CLI when needed

The CLI baseline for these examples is `2.1.0`, installed separately from the Python SDK. After preflight, use a route approved for the selected CLI release. For example, if Homebrew is already available and approved:

```bash
brew install orbitronai-repo/novaos/novaos-cli
novaos-cli version
novaos-cli --help
novaos-cli init --help
```

Check that `novaos-cli version` reports `2.1.0` before using these examples. If the channel installed another version, obtain the approved 2.1.0 release from the official release page and verify its checksum. The [official CLI repository](https://github.com/OrbitronAI-Repo/novaos-cli) also documents npm and verified release downloads. Follow that source for prerequisites, checksums and current platform support. Confirm A2A scaffolding, manifest validation and publication support for the chosen version. SDK installation does not install the CLI or establish hosted access.

## Initialize the hosted CLI environment

Before browser sign-in, follow [configure a hosted environment and sign in](cli-environment-and-login.md). Installing the CLI does not create a hosted `staging` entry. Obtain the approved API base, IAM service base and CLI client ID, create the named environment, then inspect `env show --verbose`. Use the IAM base without a trailing slash; do not pass an OIDC issuer ending in `/oidc` to `--iam-url`. Correct any winning flag or environment-variable override before login.

## Prepare hosted work separately

Confirm the target's required runtime and architecture and the authorized delivery route, as well as the review and installation ownership identified during preflight. Container image publication requires a working Docker daemon with BuildKit and a build environment compatible with the actual target architecture.

| Required capability | Additional preparation |
|---|---|
| Model inference | Enabled model, supported connection/route and caller access |
| Document retrieval | Indexed collection, processing readiness and caller access |
| Business tools | Available operation, correct connection and permitted data scope |
| Human input | Compatible Agent and interface with supported continuation |
| Backend application | Registered Service Account, its installation and approved token scopes |

If an import is missing, check the active Python environment and selected package. If the CLI is absent, check the approved installation and PATH. If a target dependency is unavailable, obtain a compatible bundle; do not copy the workstation's environment into the container. Continue with [building](build-an-agent.md) after prerequisites are met.
