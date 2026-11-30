# Start with a supported workstation

This skill currently supports the deployment workflow from **macOS only**.
On Windows or Linux, stop its installation/deployment instructions and use a
supported Mac. You may still read the concepts. This is the scope of this skill;
it is not a claim that the SDK or hosted container runtime only supports macOS.

## Get the folder ready

Obtain the complete `nova-guide` folder from an authorized provider.
The [public skills entry](https://github.com/OrbitronAI-Repo/novaos-skills) may
not yet contain this package. If it arrives as an archive, double-click it in
Finder to extract it. Keep `SKILL.md`, `scripts` and `references` together. You can read these files without installing an assistant skill.

To run the check below, open a terminal at the extracted folder: use the
integrated terminal of an assistant or editor after opening that folder, or
Finder's “New Terminal at Folder” service if enabled. Confirm visually in Finder
that the folder contains `SKILL.md` and `scripts/preflight.py`. Paste the whole
check into the terminal and press Return. Its first command is the read-only
workstation check; no account or SDK is required.

If neither folder-opening option is available, open the macOS Terminal app.
Type `cd ` with a trailing space but do not press Return. Drag the extracted
folder from Finder into the Terminal window, then press Return. This selects
the folder; it does not install software. Run the check below next. Its folder
check tells you if you selected the wrong location without printing a path.

To load the guidance into an assistant, use that host's documented skill-loading
method for the complete folder and reload skills if required. Host procedures
vary; loading the folder does not create an Agent or grant access. If you only
want to read the material, start with [the human guide](../USER-GUIDE.md).

## First action: inspect the environment

Start in the extracted skill directory. Before installing anything, run this
shell check. It reports missing prerequisites and does not install software:

```sh
if [ ! -f SKILL.md ] || [ ! -f scripts/preflight.py ]; then
  printf '%s\n' 'Wrong folder: open the extracted skill folder containing SKILL.md and scripts/preflight.py.' >&2
  false
elif [ "$(uname -s)" != "Darwin" ]; then
  printf '%s\n' 'Unsupported platform: this deployment skill currently supports macOS only.' >&2
  false
elif ! command -v python3 >/dev/null 2>&1; then
  printf '%s\n' 'Missing Python: install Python 3.12 or later, then repeat the check.' >&2
  false
else
  python3 scripts/preflight.py --mode setup
fi
```

The check reads only local tool state. It does not log in, install packages,
publish an Agent, change system configuration or print account details, paths
or credentials. Resolve a required missing check before continuing. A setup
pass means the environment is ready to begin setup, not that deployment is complete.

## Learn what you are setting up

Read [the company and product introduction](company-and-product.md) first.
It explains OrbitronAI, NovaOS, the product family and the difference between
the platform, SDK, CLI and this instruction package. You do not need an existing
Agent project to start reading it.

Choose your next step: use an existing Agent with the owner's entry and permitted
account; build visually with the [Studio guide](../references/studio-first-workflow.md);
or build/integrate code with [SDK, CLI and environment setup](setup-and-compatibility.md).
The software development kit (SDK) is a Python library; the command-line
interface (CLI) is a separate terminal tool. Studio or an existing Agent does
not require installing them just to use its interface. The setup guide gives the
supported Python requirement and acquisition routes. Use a dedicated project
environment; Homebrew is an option, not a universal prerequisite.

## Know where each resource lives

| Resource | Entry | What to use it for |
|---|---|---|
| Company and product information | [OrbitronAI](https://orbitronai.com/) | Understand the company and NovaOS product context |
| SDK source and releases | [novaos-agent-sdk](https://github.com/OrbitronAI-Repo/novaos-agent-sdk) | Obtain the Python Agent development library |
| SDK guides and API documentation | [SDK documentation](https://orbitronai-repo.github.io/novaos-agent-sdk/) | Read version-specific examples and interfaces |
| CLI source and installation | [novaos-cli](https://github.com/OrbitronAI-Repo/novaos-cli) | Obtain the separate command-line tool |
| Instruction package and public updates | [novaos-skills](https://github.com/OrbitronAI-Repo/novaos-skills) | Obtain a published skill and its references when available |

If the public skill package is not yet available, use the reviewed package
provided for this task. Do not infer that an unpublished link contains the new
version. No NovaOS account, organization or service address is bundled here;
obtain your own authorized access through the deployment handover.

## Recheck before deployment

After installing the selected dependencies, run:

```sh
python3 scripts/preflight.py --mode deploy
```

This mode checks the container publication toolchain, including the SDK, CLI,
Docker client, local daemon and BuildKit tools. It does not contact a remote
Docker builder. A `blocked` result identifies local prerequisites to resolve;
`local_tools_ready` still leaves target access, registry permissions, platform
compatibility and the real deployment task to verify separately.

For an introduction or SDK-only caller task, Docker is not required. Read the
appropriate [task route](../SKILL.md#choose-the-next-useful-step); do not perform publication
checks or install extra deployment tools merely to read the documentation.
