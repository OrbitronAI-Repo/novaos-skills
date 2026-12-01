# Coordinate local, installed and external Agents

Coordination combines results from explicitly selected Agents; a router choosing one path and a coordinator calling several paths solve different tasks.

## Choose the collaboration pattern

| Pattern | Contract and ownership | Appropriate use |
|---|---|---|
| Conditional routing | A deterministic condition selects the next branch | A known field or rule determines which path applies |
| Semantic routing | A model classifies the request; the selected branch must be checked | The input needs interpretation before selecting a specialist |
| Parallel specialists | Independent calls share a bounded input and produce distinct outputs | Availability and policy can be checked independently |
| Sequential specialists | Each next call needs the preceding output | Search, then inspect sources, then synthesize |
| External A2A team | A liaison calls a separately deployed provider using its advertised protocol | A team outside the platform has a supported task interface |

For Studio, consult [module behavior](studio-modules.md). A Parallel node is appropriate only for independent branches. A later merge must handle partial failures and preserve provenance; starting several branches does not make every result valid.

## Coordinate specialist work

Define each Agent's input and output contract before sending a task. Independent checks can run in parallel; dependent checks need the previous result. Validate the returned schema and distinguish an unavailable service from a valid negative result. Preserve the task references and source material needed to understand the final answer.

If a decision is required, show the requester the proposed action and its consequences. Continue the same task through the supported decision route, then read the saved result. A confirmation to prepare a request does not itself establish that an external reservation or other action occurred. A separate manager approval requires an authorized reviewer and a supported approval flow.

Use the public [SDK documentation](https://orbitronai-repo.github.io/novaos-agent-sdk/) and [Agent collaboration guide](https://orbitronai-repo.github.io/novaos-agent-sdk/guides/invoking-agents/) to select the supported client and task operations. Confirm the provider's actual contract and permissions before adapting an example.

## Coordinate an external team

1. Agree the question, permitted data and required answer with the provider. Start with a public, bounded question.
2. Obtain the actual provider deployment and supported Agent Card, skill, authentication and task operations. Publishing a NovaOS liaison does not deploy that external service.
3. Validate the Card's advertised endpoint against the approved destination. Do not infer streaming, callbacks, protocol version or restart durability from a different provider example.
4. Configure a dedicated provider credential in the liaison's Secrets and its endpoint in Configuration. Send the NovaOS execution token only to the approved NovaOS service and intended token audience. A matching hostname is insufficient if it hosts multiple services. Use the provider's dedicated credential for its endpoint and prevent Authorization headers from following redirects to an unapproved service or audience.
5. Prove a direct provider task using the permitted authentication. Retain its task ID and retrieve its final artifact before integrating the liaison.
6. Publish, review and install the liaison for the intended person or Service Account. Recheck the installed version and configuration.
7. Send the agreed question. Follow the provider's task lifecycle, preserving both the platform run and the remote task references.
8. Inspect each required specialist contribution and final artifact. A completed envelope can still contain a failed specialist or an unsupported claim.
9. Independently retrieve the provider task and the same saved NovaOS result. Compare the question, sources, conclusions and task references.

Provider task operations and retention differ. Follow the provider's documented interface to inspect the result and any supported task details. Compare its artifact with the original request and the saved result. If a task is unavailable, inspect its supported recovery path before submitting the work again.

## Input, cancellation and recovery

Continue a waiting task with the required user input and the original task identity. Do not start a new run merely because a stream ended. Propagate an authorized cancellation to owned child tasks where the protocol supports it, then inspect each outcome; cancelling the parent does not prove all external work stopped. If the result of an external write is uncertain, inspect the destination and idempotency record before retrying.

Inbound applications calling NovaOS use their separately configured [Application callers and installations](application-integration.md). An outbound liaison does not create an inbound A2A endpoint or grant an external caller any access.
