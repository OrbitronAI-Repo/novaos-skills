# novaos-skills

Skills for building with NovaOS: instruction packages that people and AI
assistants can read to learn the platform and its developer tools.

| Skill | What it covers |
|---|---|
| [nova-guide](skills/nova-guide/README.md) | Nova persona and first-use welcome, progressive Agent development, staged project checks, A2A examples and builder-level reference material. |

Start with the [Nova Guide README](skills/nova-guide/README.md).

## Install

Each skill is a folder under `skills/` with a `SKILL.md`. Install the whole
folder, not single files.

**Claude Code.** Add this repository as a plugin marketplace, then install the
plugin:

```
/plugin marketplace add OrbitronAI-Repo/novaos-skills
/plugin install novaos@novaos-skills
```

Claude picks the skill up when your request matches it, or run
`/novaos:nova-guide`. To install without the plugin, copy `skills/nova-guide`
to `~/.claude/skills/nova-guide` (for you) or `.claude/skills/nova-guide` (for
one project).

**claude.ai.** Download `nova-guide.zip` from the skill's latest release on the
Releases page and upload it as a custom skill. Code execution must be turned
on.

**Codex CLI.** Add this repository as a plugin marketplace, then install the
plugin:

```
codex plugin marketplace add OrbitronAI-Repo/novaos-skills
codex plugin add novaos@novaos-skills
```

To install without the plugin, copy `skills/nova-guide` to
`~/.agents/skills/nova-guide` (for you) or `.agents/skills/nova-guide` in a
repository.

**ChatGPT.** On workspaces that allow skill uploads, upload `nova-guide.zip`
from the skill's latest release as a skill.

**Other assistants.** Give the assistant the `skills/nova-guide` folder and
point it at `SKILL.md`.

The skill's checks and lookups are Python scripts. Where the assistant can't
run code, it can still read the guidance, but it can't run those checks.

## Versions

Each skill release is a Git tag named `<skill>/v<version>`, for example
`nova-guide/v1.0.0`, with release notes on the repository's Releases page.
To use a fixed version, check out its tag rather than the latest `main`.

## How this repository is updated

Every commit here is made by an automated release process. Direct pushes and
pull requests are not merged. To report a problem or suggest a change, open
an issue and name the skill and version.

## License

GNU Affero General Public License v3.0. See [LICENSE](LICENSE).
