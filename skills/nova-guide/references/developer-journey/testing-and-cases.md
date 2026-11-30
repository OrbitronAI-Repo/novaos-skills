# Stage-appropriate testing

Define requirements, inputs and observable expected results before executing. Register reusable cases in the authorized project/repository; keep dated attempts separate from definitions. Reuse existing cases instead of creating duplicate lifecycle suites.

Before publication: official manifest validation, source/manifest/dependency consistency, normal and invalid input, protocol and error behavior, and exact-artifact constraints when the user requests publish readiness. Require A2A for every Agent and verify the actual SDK/implementation contract.

After an authorized test deployment: correlate publication/review, owner-bound installation, fresh invocation, actual model/tool behavior, business output and independent persisted-result readback. Test the requested user/API/Service Account route separately; one cannot substitute for another.

For writes or approval: verify actual effect classification, caller rights, pending operation, native pause/resume and no duplicate side effect. For advanced Agents add only applicable dependency failure, cancellation, retry, budget, concurrency, checkpoint and cross-Agent cases.

Follow [verification and recovery](../verification-and-recovery.md) for execution and saved-result checks. Retain the actual commands, outputs and relevant screenshots in the authorized private project location; keep credentials out of the evidence. Do not start a live deployment merely to validate an instruction change. Skill upgrades need saved-file/reference checks and fresh-context behavioral trials with explicit scope; those trials do not prove a NovaOS deployment.
