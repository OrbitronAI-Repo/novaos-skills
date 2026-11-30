# Project review and finding contract

## Versioned rules, not remembered facts

Before judging a project, bind the rule set to current official schema/SDK/CLI and the intended target. Review the rule sources themselves for obsolete links, deprecated APIs and conflict with the maintained deployment skill. An outdated rule is a rule-source finding, not a project defect.

Suggested stable rule families:

- `SOURCE`: current authoritative source is available and version-bound.
- `INTENT`: task, input, expected output and acceptance criteria are explicit.
- `MANIFEST`: an actual per-Agent manifest exists; local-stage checks allow explicit unresolved publishing values, and a publication candidate passes the current official validator.
- `PROTOCOL`: the declaration is exactly A2A and the implementation serves that contract; no alternate transport is offered.
- `CONSISTENCY`: manifest, source, dependencies, entrypoint, tests and image agree.
- `CAPABILITY`: selected route is permitted and its contract/status is known.
- `IDENTITY`: publisher, organization, caller, instance and capability are correct.
- `BEHAVIOR`: requirement-bound normal/failure/recovery behavior is observed.
- `EVIDENCE`: version/identity/result/readback and delivery proof are retained.

Do not hardcode a universal set of required tools. Optional features create checks only when a requirement or code path needs them. Examples and schema defaults are not deployed environment settings.

## Finding shape

Each finding records: ID; type; severity; blocking stage; requirement ID; project path and JSON Pointer/source line when observed; actual and expected values; rule ID; source URI/revision; evidence; recommended actions; exact retest; state; and any explicit risk/scope decision.

Types are `PROJECT_CONFIGURATION`, `IMPLEMENTATION`, `PLATFORM_LIMIT`, `ENVIRONMENT_SETUP`, `TEST_FAILURE`, `EVIDENCE_GAP`, and `RULE_SOURCE_DRIFT`. Unknown causality stays unknown. Do not turn an empty tool listing into “platform unsupported” without resolving identity and discovery boundaries.

## Repair and retest

`OPEN -> PROPOSED -> CHANGED_PENDING_RETEST -> RESOLVED_VERIFIED` is the normal path. `DEFERRED` retains the original blocker and next step. A user accepting risk does not rewrite test verdicts. Preserve source hashes before/after edits and invalidate affected checks; never reuse evidence from a different image, SDK, environment or actor as current proof.

If an external operation's result is uncertain, reconcile the original operation before replay. Source changes, entitlement changes, a genuine human response and simple reinspection are different remedies; do not republish an unchanged Agent for every error.

## User-facing issue card

Explain the impact first, then location, observed/expected behavior, evidence and source, options with trade-offs, and what will be rerun. Keep detailed logs expandable or linked. Never expose secrets or unrelated tenant data.

For a sample enum failure, state that the input is illustrative. For actual findings, quote only values and locations observed in the supplied project.
