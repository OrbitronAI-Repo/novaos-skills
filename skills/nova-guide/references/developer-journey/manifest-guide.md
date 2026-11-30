# Explain the Agent manifest

A manifest is the Agent's declaration: it identifies the Agent, tells the platform what to load, and describes the capabilities and configuration it needs. Every Agent requires its own declaration before execution. The Agent transport is A2A.

Explain fields when they become relevant; do not hand a first-time user an unexplained full schema.

| Field group | Explain to the user | Evidence needed |
| --- | --- | --- |
| Identity | Which Agent this is and who publishes it | Actual project name/version; authorized publisher when the target stage requires it |
| Protocol | How NovaOS exchanges requests and results with the Agent | `protocol: "A2A"` plus a matching implementation |
| Runtime and entrypoint | Which code/image to load | Current SDK and real source entrypoint; supported image when the target stage requires it |
| Skills | What work the Agent advertises | Registered handlers and their actual inputs/outputs |
| Permissions and dependencies | Which capabilities the Agent may call | Only the chosen operations with correct identity and grants |
| Configuration | Which settings must be supplied | Required names, supported secure setup, no secret values in chat |
| Limits | When work must stop or ask for help | Task-appropriate time/step/cost bounds supported by the target |

These are explanation groups, not universal field names. The current official schema defines exact spelling and required structure. Derive a draft from the selected behavior and validate it; do not invent convenient keys as if they were supported manifest fields.

When a value is missing, say what it enables, how the user obtains it, and what can proceed while it is missing. For example, the authorized publisher identifies the owner who can submit this Agent; a generated placeholder is not a valid owner. A supported base image must be verified in the intended target.

For a protocol mismatch, inspect both declaration and source. Do not rename an unsupported server's protocol field and call it converted. A corrected declaration still needs matching SDK behavior and applicable tests.

## Exact fields for the public CLI contract

The manifest schema in the [public CLI v2.1.0](https://github.com/OrbitronAI-Repo/novaos-cli/tree/v2.1.0) requires `name`, `protocol`, `publisher` and `base_image`. Set `protocol` to `A2A` and `schema_version` to `"2.0"` explicitly, so no defaults are supplied that the project never approved.

- `name`: the Agent identifier. Follow the selected CLI schema's naming constraints.
- `version`: the Agent release version, separate from the instruction skill and SDK versions.
- `publisher`: an authorized publishing entity. Organization membership alone does not establish publishing access.
- `base_image`: a target-supported image. Matching the schema's image-name pattern does not prove that an image is available or approved in the environment.
- `agent_module`: the importable Python `MODULE:ATTRIBUTE` containing the `AgentBuilder` object. In the bundled greeting this is `example_agent:agent`. The local HTTP server uses `example_agent:app`; these entrypoints serve different purposes.
- `skills`: an array of objects; each has a `name` matching its registered handler. Optional descriptions and input/output schemas must describe the actual interface.

Use the [greeting manifest](../example_agent.manifest.json) or [policy manifest](../example_policy_agent.manifest.json) with its corresponding source. The publisher and image placeholders make these **local practice drafts**, not valid publication artifacts. The policy handler receives a string containing JSON, so its manifest input is a string; the handler parses and validates the content.

For a CLI-created project preserve the full generated manifest, including required runtime, resource, network, configuration and permission declarations. These examples are not replacements for that generated file. Check the selected CLI's validator and [build guide](../build-an-agent.md) before publication. Do not copy a permissive sample grant to fix an access error.

Before publishing, from the prepared project run the documented current command:

```sh
novaos-cli manifest validate manifest.json
```

Resolve every required field and inspect the real source, dependencies and target. Schema validation cannot inspect live permissions, prove A2A behavior or establish a successful deployment.
