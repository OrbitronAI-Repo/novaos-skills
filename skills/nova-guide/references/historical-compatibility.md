# Check an existing Agent for the supported A2A route

The current package requires an A2A manifest and an A2A implementation. Review the [official SDK guides](https://orbitronai-repo.github.io/novaos-agent-sdk/) matching your chosen version before adapting an existing Agent or caller. Use matching versions of the SDK, CLI, protocol and dependencies, and confirm target deployment support with its owner.

## Prepare and verify a migration

1. Inventory the Agent's input and output contracts, dependencies, caller, installation and version. Keep the working artifact and representative test cases.
2. Prepare a separate environment and follow the migration guide for the Agent and its caller. Keep credentials out of code and logs.
3. Check valid input, rejection and relevant failure recovery. Inspect the actual output and retrieve the saved result using the supported interface.
4. Complete the required release review and install the intended version for the actual user or Service Account. Verify the caller's permissions and the result in the target environment before switching traffic.

A local import or completed execution status alone does not prove that the hosted business result is correct. A new published version does not by itself establish that an existing installation has been updated.

## Maintain access and operations

Review organization access, service identities, logs, limits and audit with the responsible administrator. During credential rotation, coordinate the replacement with the application owner and test the intended application path. When authorized, verify that the old credential has been revoked. Match the caller and reporting period when reconciling usage; check a limit's actual enforcement before relying on it.
