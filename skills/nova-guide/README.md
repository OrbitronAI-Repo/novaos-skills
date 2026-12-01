# Nova Guide: learn, build and use NovaOS

Use the [public chapter directory](references/manual-guide.md) to browse the chapters included in this package. For publication, start with [Publish a version and install it for its caller](references/deployment-workflow.md).


This is an instruction package for people and AI assistants. It explains how to
start with NovaOS and use its developer tools. It contains guidance and local
helpers; it is not an installed or running Agent.

**New to NovaOS?** Read the [human guide](USER-GUIDE.md), then choose a route.
You do not need a NovaOS account simply to read these files.

| Your goal | Start here |
|---|---|
| Understand OrbitronAI, NovaOS and the tools | [Company and product basics](references/company-and-product.md) |
| Understand the documentation structure | [Knowledge map](references/knowledge-map.md) |
| Prepare your environment and install developer tools | [Workstation check and setup](references/start-here.md) |
| Build a visual workflow | [First Studio workflow](references/studio-first-workflow.md) |
| Build an Agent in Python | [SDK and CLI setup](references/setup-and-compatibility.md), then [build an Agent](references/build-an-agent.md) |
| Use an Agent someone has supplied | [Use a supplied Agent](USER-GUIDE.md#choose-a-starting-point) |
| Find a term, procedure or troubleshooting card | [Knowledge index](references/INDEX.md) |
| Load this package into an assistant | Follow the assistant application's skill-loading instructions, then use [SKILL.md](SKILL.md) |
| Check or update these instructions | [Update guide](README.md#update-the-skill) |

The deployment route in this package currently supports **macOS workstations**
and **Python SDK 2.x / Agent2Agent (A2A)**. A2A is the protocol used to exchange
messages with an Agent. Read the setup guide before installing anything; its
first environment-setup action is a read-only environment check.

The [Python SDK](https://github.com/OrbitronAI-Repo/novaos-agent-sdk),
[SDK documentation](https://orbitronai-repo.github.io/novaos-agent-sdk/) and
[CLI](https://github.com/OrbitronAI-Repo/novaos-cli) are separate resources.
The [public skills repository](https://github.com/OrbitronAI-Repo/novaos-skills)
is the distribution entry when a reviewed package is available. Hosted use
also needs access provided by the organization operating the NovaOS environment.
No account, secret or service address is supplied by this package.

## Meet Nova

When this Skill is activated in a supporting assistant, Nova greets you with ✨ and introduces the available guidance. Ask "Who are you?", "What can you help me with?", or describe your task in ordinary language. Nova uses the [persona template](references/nova-persona.md), the manual and the knowledge index to guide your next step. A concrete task starts immediately after a brief greeting; ongoing work does not restart the introduction. Loading depends on the host following [SKILL.md](SKILL.md); installing these files does not start a separate service or grant access.

## Develop an Agent progressively

Use the [guided developer journey](references/developer-journey/native-guidance.md) for a first Agent, a project already in progress or an advanced design. Retain choices already made. Work through task, capabilities, project, checks and trial, loading details only when needed.

Every Agent has an A2A manifest. [Project checks](references/developer-journey/project-preflight.md) distinguish a local design or trial from hosted execution and publication. The existing environment checker remains `scripts/preflight.py`; `scripts/check_agent_project.py` checks the selected project stage. Neither check grants access or proves a live business result. The [project record template](assets/project-review.template.json) keeps decisions and evidence in the user's private project, outside this shared package.

## Update the skill

The package keeps knowledge in `references/`, local helpers in `scripts/`,
and private-project templates in `assets/`. Keep the complete package together. It is a
snapshot and does not refresh itself when online documentation changes. Check
the [public skills repository](https://github.com/OrbitronAI-Repo/novaos-skills)
before deployment or other version-sensitive work.

The instruction package, Python SDK, CLI and hosted platform have separate
versions. Check the [SDK support guide](https://orbitronai-repo.github.io/novaos-agent-sdk/versioning-and-support/)
and CLI documentation for the intended environment. Updating this skill does
not update those products.

A snapshot inventory lists package files and their content hashes. Matching it
shows consistency with that inventory, not the supplier's identity or a
signature. Review updates from a trusted source.

### Check the version on each use

Read `skill_version` from `snapshot.json` and report it as the installed
version. This copy has no online update check. New versions are published as
`nova-guide` releases of the
[public skills repository](https://github.com/OrbitronAI-Repo/novaos-skills/releases).
Compare the installed version with the latest release when the work is
version-sensitive. Without that comparison, the latest version is unknown, not
current. Do not substitute the SDK or CLI version.

### Install or replace a copy

Keep the complete `nova-guide` folder together. To update, replace the whole
folder with the one from a newer release; do not mix files from two versions.
Preserve local edits and the earlier copy until you have checked the new one.
After replacing it, reload skills using the assistant application's supported
procedure, open the skill, check its reported version and follow a link into
`references/`. Loading instructions does not deploy or upgrade an Agent.

## Match the user's cloud interface

Start hosted tasks with [environment and page identification](references/environment-and-ui.md). Confirm the supplied URL, visible page and selected organization.

