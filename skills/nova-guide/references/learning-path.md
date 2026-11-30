# Learn from one task to a hosted result

Use this route when creating an Agent that a person or application will use.
Begin with one task whose answer you can check, then add resources deliberately.

## A practical sequence

1. **Define the task.** Specify input, expected output, permitted side effects and
   one meaningful failure case. Decide whether people use Marketplace Chat or an
   application backend calls the Agent.
2. **Learn the smallest behavior.** Implement one deterministic skill, such as a
   greeting or explicit rule check. Check valid input, rejection and correction.
3. **Read the result again.** Use the returned identifier with the same interface.
   Retrieval while a sample server is running does not establish restart recovery.
4. **Deliver the version.** Prepare a compatible package, complete publication
   and review, then install for the intended caller.
5. **Exercise the hosted installation.** Submit the agreed input and reopen its
   saved result as that caller.
6. **Add required capabilities.** Prepare a model, indexed documents or tool
   access only when the task needs them. Check each additional operation.
7. **Complete application handover.** If a backend is involved, follow its direct
   call with a task from an intended user's application session.

## Grow the task in understandable stages

| Goal | Prepare | Inspect |
|---|---|---|
| Explicit rule decision | Allowed inputs and a documented rule | The decision and reason, including a refusal |
| Document-informed answer | An accessible indexed collection and approved model | A relevant answer supported by the designated source |
| Specialist coordination | Each specialist's installation or supported endpoint and caller access | Each specialist result and the combined output |
| Human decision | Supported waiting/continuation controls and an appropriate decision-maker | The saved decision and matching final effect |

For a concrete rule-checking exercise, start with the bundled [policy example](examples.md#structured-borrowing-policy-decisions): send one to three fictional titles for seven days and inspect `within_policy` and `reservation_created: false`. A 30-day input is a completed `outside_policy` assessment; malformed input is rejected. Correct it and read the new result. Retrieve the original task while the same local server is running; this does not prove restart durability. Follow [document-based practice](knowledge-and-models.md#practice-with-a-source-limited-policy) and [specialist coordination](agent-collaboration.md#coordinate-specialist-work) for the later learning goals. Their complete projects are not bundled in this skill; the current manual contains source files and the hosted exercises require additional resources.

Do not assume that an example's skill, fields or resources exist in another
Agent. A greeting checks dispatch; it does not exercise a model, Knowledge,
Memory or business tool.

Before sharing, supply the entry point, organization, Agent/version, intended
caller, sample input, expected result, result-retrieval instructions and support
route. Start implementation with [setup](setup-and-compatibility.md).
