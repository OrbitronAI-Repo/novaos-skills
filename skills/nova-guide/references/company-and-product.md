# Understand OrbitronAI and NovaOS

Start here if the company, platform and developer tools are unfamiliar. This is a practical orientation, not a promise that every capability is enabled in your organization's environment.

## The company and platform

[OrbitronAI](https://orbitronai.com/) builds enterprise artificial intelligence
(AI) Agent products. **NovaOS** is its platform for building and operating
Agents and workflows. Its public overview describes controls, integrations
and a Marketplace for packaging and reusing Agents. The capabilities available
to you depend on your organization's environment and permissions.

## What an Agent does

An **Agent** receives input, carries out a defined task and returns a result. It may use rules, a model or tools. A hosted Agent is a released Agent installed for an intended user or backend caller in a NovaOS environment. Publication, approval, installation and execution are separate stages. The environment owner supplies the actual entry, access and supported features.

## Choose the right building route

First decide what you want to accomplish. To **use an existing Agent**, ask its
owner for its entry, permitted account and input instructions; inspect the result.
To **build visually**, ask for Studio access and use the Studio guide below.
To **build or integrate in Python**, use the software development kit (SDK) and,
only when the selected task requires it, the command-line interface (CLI). An
instruction skill is the guidance folder you are reading, not a hosted Agent.

For hosted tasks, obtain the actual service entry and organization, then verify
that your account can perform the intended action. A local check or installation
is not an access grant. A published release is not yet necessarily approved,
installed for your caller or successfully exercised with a real input.


| Item | What it is | When it helps |
|---|---|---|
| NovaOS | The platform and its governed execution, integration and distribution capabilities | Run or manage the delivered Agent in the intended organization |
| Studio | A visual workspace for connecting and configuring workflow steps | Build and test a visual workflow; see [the Studio quick start](../references/studio-first-workflow.md) |
| Python SDK | A programming library for building or calling an Agent | Develop an Agent or integrate code using the supported SDK version |
| CLI | A separately installed command-line tool for Agent project and publication operations | Scaffold, validate or publish where the selected CLI and environment support the task |
| Instruction skill package | Guidance such as this package that an assistant can read | Find and follow the right procedure; loading it does not create or deploy an Agent |

For this package's Python route, use SDK 2.x / Agent2Agent (A2A) guidance. The SDK, CLI, NovaOS platform and this instruction package have separate versions. Check their compatibility for the target environment; installing a library does not create hosted access or publish an Agent.

## Start on a Mac

This package's **workstation setup and deployment instructions support macOS only**. This does not establish the operating-system support of Studio, the SDK or the hosted runtime. If a reader asks for a non-macOS workflow, stop at the scope boundary and consult the appropriate current official documentation instead of adapting these steps as supported instructions.

After the read-only environment check, learn the basics here. For actual hosted work, confirm the intended task, assigned environment, organization and caller. Follow [setup and compatibility](setup-and-compatibility.md) for the compatible Python SDK and optional CLI, or the [learning path](learning-path.md) for the sequence from a small task to a hosted result. For a visual workflow, use the Studio guide instead. Do not publish or change access merely because an example describes those actions.

## Public references

- [OrbitronAI overview](https://orbitronai.com/)
- [NovaOS platform overview](https://orbitronai.com/nova-os/)
- [Python SDK repository](https://github.com/OrbitronAI-Repo/novaos-agent-sdk)
- [CLI repository](https://github.com/OrbitronAI-Repo/novaos-cli)
