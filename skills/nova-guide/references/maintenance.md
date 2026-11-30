# Maintain credentials, connections and installed versions

Use this reference for an existing Agent delivery. Coordinate changes with the
application owner and use the authorized controls for the selected organization.

## Rotate an application credential

1. Identify the Service Account actually used by the backend.
2. Open its supported **Secret & Rotation** view and inspect issue date, expiry,
   displayed policy and rotation history.
3. Have the authorized administrator follow **Rotate secret** and its displayed
   steps. Update the backend's protected secret storage with the backend owner.
4. Obtain a fresh access token and run one small agreed request.
5. Reopen its saved result and rotation history. Use the environment's displayed
   overlap/retirement policy before retiring an older credential.

Do not confuse token expiry with client-secret expiry. For `invalid_client`,
check the matching client ID, stored secret and validity without exposing them.

## Restore a connector's authentication

For a shared organization connection, its authorized owner uses the supported
Connections **Reconfigure** route. For personal OAuth, the account holder follows
the supported reauthorization flow; organization administration does not replace
that person's consent. Confirm the organization and connection before changing
anything. Retry one required read-only operation and inspect the result.

## Compare release and installation versions

Identify the Agent, Publisher and intended version. Have an eligible reviewer
confirm release availability, then inspect the actual caller's installation and
its resolved version. They can differ. Coordinate an approved update and run the
same small input through the changed installation; reopen its result.

Read the confirmation before any lifecycle action. **Unpublish** and **Withdraw**,
where offered to an authorized administrator, are availability actions; they are
not a documented one-click rollback. Do not assume a catalog change removes old
installations, conversations or external writes.

For a problem, preserve the current working settings, inspect saved state and
give the appropriate owner the version, request identifier, time and redacted
error. Use [verification and recovery](verification-and-recovery.md).
