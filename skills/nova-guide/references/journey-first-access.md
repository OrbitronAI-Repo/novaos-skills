# Get first access and find the correct workspace

First [identify the current deployment and page](environment-and-ui.md). The control names below are examples: use the equivalent visible function in this deployment, confirm the selected organization and resource, and stop the affected action if the equivalent cannot be identified.

## Start here if you are the user

Ask the colleague or team delivering your Agent or application to fill in these details for your first task. Keep them together with the entry they send you. These are handover instructions; do not include passwords, keys or other secret values.

| Detail | What your delivery team supplies |
| ---| --- |
| Your task and entry | What you will do, and the exact application or Chat address, or installed Agent name and where to open it. |
| Sign-in and organization | The supported sign-in method, account to use and intended organization; how to recognize the correct context in this entry. |
| First input and expected result | One copyable, non-confidential sample and the facts or fields you should check in its result. |
| Find the result again | The supported steps for reopening or retrieving the same result. State if this entry does not retain results. |
| Data and support | What data you may submit, what to do if access or the task fails, and the support contact or channel. |

**Your first task:**

1. Open the supplied entry and follow its sign-in instructions. Use [Sign-in and caller identity](authentication.md) only if this entry uses NovaOS sign-in; a business application may use its own login.
2. Confirm the account and organization using the supplied instructions before submitting work.
3. Submit the supplied sample and compare the answer or saved record with its expected facts and fields.
4. Follow the supplied retrieval steps. If this entry does not retain results, follow its instructions for keeping your output; saving a separate copy does not establish that the entry retained it.

**Missing these details?** Send this request to the person or team who gave you the task:

> I have been asked to use this Agent or application. Please send me the entry, sign-in and organization instructions, one sample input and expected result, how to find the result again, and the support contact.

For a business application, continue with **Steps 3–5** below. **Administrators and delivery teams** follow Steps 1–2 and 6. For an installed Agent, continue with [Deliver and use an Agent](user-journeys.md); for a supplied Studio Chat link, use its own task instructions.
## The outcome you want

Help a colleague sign in, enter the intended application in the correct organization, complete one permitted task and reopen its result. **Administrators and the application owner** prepare Steps 1–2; **the user** follows Steps 3–5 with the supplied access. The handover team completes the approved access check in Step 6.

This journey explains first access. Use [application integration](application-integration.md) when an application backend also calls NovaOS.

## Before you begin

The application owner supplies the exact application entry, sign-in route, intended organization, approved business role and a small task with an expected result. The administrator confirms that the organization exists and that the person's account can use the supported login route. Prepare the application's backend caller separately where required.

**If you need access:** ask the colleague or team who gave you the task to provide the exact application entry, sign-in instructions, organization, approved business role, one small sample task with its expected result, and a support contact. Once access is prepared, start at Step 3; use [Sign-in and caller identity](authentication.md) when your supplied route uses NovaOS sign-in.
An application user does not need administration or publishing access solely to use the application. Organization roles, global roles, application permissions and backend credentials serve different purposes.

## Step 1 — Confirm the application, organization and account route

Start with [Application Setup, User Access and Integration](application-integration.md). Confirm whether the person uses NovaOS sign-in or the application's own sign-in.

For NovaOS sign-in, confirm the intended account and organization. Ask company IT or the platform contact to prepare any required SSO connection before first use.

If the application uses its own accounts, its owner provides that account-creation and login procedure. Creating a NovaOS Service Account does not create these human accounts.

## Step 2 — Prepare membership and the required application access

For an existing account, ask the authorized administrator to verify membership in the intended organization and the role required for the application.

For a new account, ask the administrator which enrollment route is supported and confirm the full scope of any invitation before it is sent.

Before sending an invitation, ask the authorized administrator to confirm all access that the action may grant, and obtain approval for that complete scope. If it is not approved, use the administrator's supported alternative. Inspect the saved invitation and effective organization and platform roles immediately after sending, then again after acceptance, cancellation or membership changes. Withdraw any out-of-scope grant through the supported procedure. An invitation status alone does not establish effective access.

The application owner confirms the user's business permissions and the supported application entry. An accepted invitation and a saved member row do not establish those permissions.

## Step 3 — Accept any invitation and sign in

The recipient uses their own session and the exact invited account. Where an invitation applies, complete its displayed acceptance steps and confirm the resulting membership. An invitation verification code is separate from an application login session.

Follow [Sign-in and caller identity](authentication.md) for NovaOS sign-in. Use email-code login only when that route is actually offered and approved. If no supported route works, provide the account and displayed error to the platform contact before continuing.

## Step 4 — Open the application and verify its organization

Open the entry supplied by the application owner. Check the visible account and organization inside the application, even when the Portal already shows the correct organization.

If the application shows another organization, use its supported selector. If no selector is available, stop and ask the application owner to correct the assigned entry or organization handling. Do not continue a business task in an unintended organization.

Refresh normally and confirm the intended context remains. A Portal session alone does not establish correct application context.

## Step 5 — Complete one useful task and reopen it

Submit the agreed small input through the application. Inspect the useful output or saved record, then reopen the same request or conversation.

For a backend SA integration, the application owner checks that this application request used the intended organization's account and installation and corresponds to the returned run. A separate test-console result cannot replace this user-visible task.

## Step 6 — Confirm the access boundary and hand over

Using designated test accounts and an approved safe exercise, confirm one permitted action and one action outside the assigned role. Repeat the permitted action after a fresh sign-in and check the application organization again. Do not use a global administrator as a substitute for an ordinary business user.

**You are done when:** The intended person can sign in, select the correct organization, complete the permitted task and verify its result. If the application retains results, reopen the same saved result; otherwise verify the supported separate-copy procedure with its owner.

## If the journey stops

| Symptom | Next action |
| ---| --- |
| Invitation accepted but login unavailable | Confirm the supported login route for that exact account. Resending the invitation does not create a missing route. |
| Login succeeds but the application is unavailable | Ask the application owner to check the assigned application access and entry. |
| Application opens in another organization | Stop, correct the context through the supported flow, then repeat refresh and first-use checks. |
| Backend test works but the application task fails | Compare the application session, organization and actual backend request with the working caller configuration. |
| Task is accepted but has no usable result | Keep its request reference and follow [Journey 6](journey-reopen-result.md) before retrying. |

## Continue your work

If the Agent or backend integration is not ready, its owner follows [Journey 2 — Deliver and use an Agent](journey-deliver-and-use.md). Once this access journey works, use the relevant application task. The [detailed manual](application-integration.md) remains the shared reference for the administrator, application owner and user.

[Back to User Journeys](user-journeys.md)
