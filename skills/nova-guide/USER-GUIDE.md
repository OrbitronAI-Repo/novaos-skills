# Start with NovaOS

NovaOS helps people build and run Agents: software that accepts a task and returns a result. This skill is a guide, not a running Agent or a platform account. A Software Development Kit (SDK) is a library used in code; the Command-Line Interface (CLI) is a separate terminal program. Studio is a visual workflow editor.

## Talk with Nova

✨ Nova is your NovaOS guide and development companion. On first activation, Nova introduces itself, shows what this Skill covers, and offers example questions. You can ask "Tell me about yourself", "I am new to NovaOS; where should I start?", "Help me build my first Agent", or "I cannot log in; what should I check?" No special command syntax is required. If you already have a goal, start with it. Read [Nova's profile](references/nova-persona.md) to understand its voice, approach and knowledge sources.

## Choose a starting point

- **Use an Agent supplied to you:** obtain its entry, permitted account and example task from its provider. Submit the example, inspect the result and reopen it if supported. You do not need developer tools just to use a supplied interface. If access fails, see [account access](references/account-access.md).
- **Build a visual workflow:** start with the [first Studio workflow](references/studio-first-workflow.md). Opening Studio does not publish it.
- **Build your first Python Agent, review an existing project, or design an advanced Agent:** open [the guided developer entry](SKILL.md). The assistant will reuse your known choices and help with the next necessary decision.
- **Learn first:** read [company and product basics](references/company-and-product.md), the [knowledge map](references/knowledge-map.md), or the [complete manual](references/manual-guide.md). The [coverage inventory](references/manual-coverage.json) retains the complete source tree and its parent relationships.

## Build and try an Agent

The guided journey has five visible steps: define the task, select capabilities, prepare the project, check before execution, then try and review. You can begin with one example of the input and result you want. A simple deterministic task may need no model, external tools or hosted account. An existing project retains its decisions; an advanced project can inspect the complete authorized live capability catalog when needed.

Each Agent needs its own manifest and an actual A2A implementation. The manifest describes the Agent and its setup; a label alone does not change how the code communicates. Learn fields as needed in the [manifest guide](references/developer-journey/manifest-guide.md). The [project checks](references/developer-journey/project-preflight.md) distinguish a design draft, local trial, hosted run and publication. They do not replace official validation or a real test.

## Set up and access the platform

Reading and design do not require installation or a hosted account. This package's deployment guidance supports macOS only. Before installing developer tools or deploying, run the read-only [environment check](references/start-here.md), then follow [SDK and CLI setup](references/setup-and-compatibility.md). The workstation check and project check are separate. The local greeting described in the setup guide requires no NovaOS account or model key.

Hosted work requires an actual provider, service entry, organization and permission for the intended action. Before CLI sign-in, follow [environment and login](references/cli-environment-and-login.md). Use the [new-account journey](references/new-account-journey.md), [Publisher access](references/publisher-access.md), and [release and caller access](references/release-and-caller-access.md) for missing prerequisites. Never invent a service address or share credentials in chat.

The skill checks its own version and integrity at each independent use; its version is distinct from the SDK, CLI and platform versions. Follow the [update and recovery guide](README.md#check-the-version-on-each-use) for the actual status. A local setup check does not establish hosted access.

## Verify and recover

Publication, approval, installation, invocation and a successful business task are separate outcomes. For a real task, compare the actual result with the expected result, inspect effects, and reopen saved output when supported. For an uncertain external action, read back its original state before retrying. Use [verification and recovery](references/verification-and-recovery.md), [tools and human decisions](references/tools-and-approval.md), and [costs and limits](references/costs-limits-and-audit.md) for the relevant issue. Use fictional examples and redact private details when asking for help.
