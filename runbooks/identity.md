# Laptop onboarding and offboarding

**Scenario:** A fictional field coordinator receives a Windows laptop. Later, HR submits a fictional departure request. Work in an isolated AD DS lab or document the steps as tabletop. Use generic assets and accounts, such as LAB-WS01 and field.user01.

## Onboarding

- [ ] Confirm the approval, start date, site, device assignment, and role-specific access with the requester.
- [ ] Confirm that the endpoint has a supported Windows edition and reaches the lab domain's DNS service. On a domain build, verify the approved domain join and device name. Record who handled provisioning.
- [ ] Create or identify the standard test user in the correct organizational unit. Apply the approved group membership only. Never put initial passwords or other credentials into tickets.
- [ ] Check Windows Update status, any pending restart, network, approved apps, camera, audio, and any dock or printer assigned to the user.
- [ ] Sign in as the standard user. Verify that a designated lab share or resource opens and that a restricted test resource still denies access. Log both outcomes.
- [ ] Record who received the device and any outstanding configuration. Tell the user how to contact support or report an issue.

## Offboarding

- [ ] Confirm authorized request, effective time, requester, and ownership of device and data return.
- [ ] At the scheduled time, disable the fictional AD account and handle lab group removal per the exercise's approved action. Keep the record so you can audit the change.
- [ ] Verify the disabled directory state and attempt a **new online** sign-in from a connected lab workstation. Record what happened. Identify cloud sessions, other services, and device recovery as separate actions managed by their owners.
- [ ] Record endpoint return status, items handed to other teams, and the final confirmation or pending status. Preserve or transfer data only under the simulated owner's instruction.

## Harder variation

Two join attempts look alike. In case A, the client uses a resolver that cannot find the lab domain. In case B, it finds the domain but the approved account lacks join rights. Capture DNS evidence before pursuing credentials or delegation. The correct next step depends on which test failed.
