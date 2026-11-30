# Nova Guide: learn, build and use NovaOS

For the full chapter-by-chapter reading route, open the [complete user manual](references/manual-guide.md). Its [linked source tree](references/manual-guide.md#complete-source-page-tree) includes all seventy-nine source pages, including nested children. The [coverage inventory](references/manual-coverage.json) preserves each parent relationship and reading destination; focused cards and the glossary remain available for quick lookup.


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
before deployment or other version-sensitive work. A link does not mean the
package has been published there; if it is absent, obtain a reviewed update from
the person or organization that supplied it.

The instruction package, Python SDK, CLI and hosted platform have separate
versions. Check the [SDK support guide](https://orbitronai-repo.github.io/novaos-agent-sdk/versioning-and-support/)
and CLI documentation for the intended environment. Updating this skill does
not update those products.

A snapshot inventory lists package files and their content hashes. Matching it
shows consistency with that inventory, not the supplier's identity or a
signature. Review updates from a trusted source. The helper checks file contents
without running downloaded programs and applies an update only when asked.

### Check the version on each use

The Agent entrypoint asks the host to run this read-only command once at the start
of each independent use:

```sh
python3 scripts/update_skill.py check --installed . --startup
```

It returns the installed `version`, a verified `latest_version` when available,
and `update_status`. The default online budget is five seconds across commit
resolution and manifest retrieval. Override it with `--timeout SECONDS` when
needed. The comparison fetches metadata only and never calls `stage` or `apply`.
Online deadline enforcement uses the supported macOS/Linux process and pipe controls; other hosts retain the local check and report online status as unavailable. If a host denies child-process cleanup, the checker reports `cleanup_unverified`: do not repeat that transport until its process-control support is fixed.

A network timeout, missing source or unavailable authentication reports
`online_unavailable` with an unknown update state, without changing the local
package. Invalid local integrity still fails closed. An unavailable check is
not evidence that the installed version is current.

A normal result can be summarized as “Skill VERSION; source VERSION; current”
or “Skill VERSION; newer version AVAILABLE”. Do not substitute the SDK or CLI
version. An older remote version is `installed_ahead`, and same-version content
changes are separately reported as `content_changed`.

The public channel may not yet have
the package, in which case latest-version status must remain unknown.

This is an instruction for the assistant host when it invokes the skill, not
an automatic operating-system hook. If command execution or Python is absent,
the host can display the manifest's installed version but must mark the online
check as not run. An available update is a notification, not permission to
replace local files.

### Install a reviewed copy

Keep the complete reviewed `nova-guide` folder together and verify it before
loading it in your assistant. If you installed a pre-release Skill under a
different name, install this as a separate folder first; this helper validates
the `nova-guide` identity and does not overwrite a differently named package.
After checking that the host loads Nova Guide, disable the earlier entry through
the host's normal Skill settings to avoid duplicate guidance. Preserve local
edits and the earlier copy until you have checked the new installation.

The Skill version remains `1.0.0`; the Python SDK and CLI retain their own
versions. A matching version number does not make differently named packages
interchangeable.

### Later updates

After installing Nova Guide, open Terminal in the installed package folder and use
its helper:

```sh
python3 scripts/update_skill.py check --installed .
python3 scripts/update_skill.py check --installed . --online --ref main
```

The first checks local inventory; the second also compares the configured package at
`main`, a branch that may change. If the online package is unavailable or the
request fails, online freshness remains unverified.

Choose one source and stage it into a **new folder outside the installed
package**. Replace the capitalized placeholders with the reviewed repository,
revision and staging folder. A checkout used here must contain the package at
`skills/nova-guide` by default, or at the externally configured package path.

For a reviewed repository already on the computer:

```sh
python3 scripts/update_skill.py stage --from-checkout "REVIEWED_REPOSITORY" --output "NEW_STAGE_FOLDER"
```

For a reviewed public revision:

```sh
python3 scripts/update_skill.py stage --online --ref "REVIEWED_REVISION" --output "NEW_STAGE_FOLDER"
```

A revision is the chosen Git version, preferably an immutable commit selected
during review. Do not run both alternatives into the same folder. Inspect the
staged documents, version and source, then from the installed package folder run:

```sh
python3 scripts/update_skill.py apply --staged "NEW_STAGE_FOLDER" --destination .
```

The helper checks the complete inventory, retains a backup and refuses to
overwrite extra or edited files. Preserve local edits and resolve a refusal
before retrying. An intentional downgrade requires `--allow-downgrade`; it is
not the normal update route.

After either route, reload skills using the assistant application's supported
procedure. Open the skill, check its reported version and follow a link into
`references/`. Loading instructions does not deploy or upgrade an Agent. This
procedure creates no schedule or automatic publication.

## Match the user's cloud interface

Start hosted tasks with [environment and page identification](references/environment-and-ui.md). Use the actual supplied URL and visible page, not a hardcoded deployment or remembered menu path. The [structured page map](references/ui-page-map.json) routes known page purposes to their prerequisite chapters.

## Recover from an interrupted replacement

If recovery detects a competing destination, the helper preserves it and any prior backup and reports the conflict. Preserve the destination and any sibling backup, inspect them locally, and resolve the competing update before retrying. If verification fails after replacement, the helper retains the failed copy in a sibling recovery folder and restores the previous package only when the destination is available. Do not discard recovery copies until the intended installed version and any local edits have been verified.
