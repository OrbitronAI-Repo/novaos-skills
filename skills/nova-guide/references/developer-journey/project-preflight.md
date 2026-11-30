# Project checks by stage

The workstation check in `scripts/preflight.py` and the project checker serve different purposes. Run the project checker from the skill folder, with the actual project directory and a new output file:

```sh
python3 scripts/check_agent_project.py --project <project-directory> --stage <stage> --output <new-report.json>
```

Choose `design`, `local-trial`, `hosted-run`, or `publish`. Supply `--manifest <file>`, `--schema <trusted-local-schema.json>`, or `--source <file>` when applicable; inspect the command's help for supported paths and behavior. The report is a local project review record, not the Agent manifest. The checker does not execute project code; static inspection cannot prove that a handler serves A2A. Run the current official validator, inspect the implementation and dependencies, and test the supported route independently. If a required source or check is unavailable, report its state as unknown or not tested.

| Stage | Review focus |
| --- | --- |
| `design` | Record the task, decisions and unresolved declaration values; a hosted account is not needed for a draft. |
| `local-trial` | Require a real per-Agent manifest and matching A2A implementation; verify dependencies needed for the chosen local behavior. A hosted publisher is not a substitute for this local evidence. |
| `hosted-run` | Add the intended environment, organization, caller, installed instance, required capability setup and permissions. |
| `publish` | Add the exact artifact and version, supported image and dependencies, target, authorized publisher and current submission contract. |

Requirements vary by actual target and behavior. Consult the current official schema and runtime rather than treating explanatory groups as universal fields. Findings should identify the precise location and stage affected, actual versus expected, evidence and source, repair and recheck. A design or readiness decision does not authorize an external write. Local results, hosted execution, publication and business acceptance are separate observations.

## Optional schema-validation dependency

The default local checks use Python's standard library. Passing `--schema` also requires `jsonschema` in the **same selected Python environment**. Prepare it in the project's virtual environment only when you need this check:

```sh
python -m pip install 'jsonschema==4.25.1'
```

Use that environment's `python` to invoke the checker afterwards. No dependency is installed automatically. A missing dependency reports `JSONSCHEMA_MISSING`, leaves schema validation `NOT_TESTED` and returns an incomplete result. An unreadable or unsupported schema also remains unverified; it is not proof that the manifest is valid or invalid. Supply a trusted, self-contained schema matching the target; external references are not fetched.

Local design and trial can proceed without a deployment schema when the stage's own checks pass. A hosted or publication review must resolve the required official schema/validator checks, plus the real target checks that this local script cannot perform.
