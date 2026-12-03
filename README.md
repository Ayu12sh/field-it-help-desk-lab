# Field IT Help Desk Lab

A personal Windows support project modeled on the duties in Blattner's IT Help Desk Intern posting. All devices, users, sites, and tickets in the lab are fictional. Record what you actually observe and label fixture-based exercises as simulations.

## Start here

1. Open [the ticket queue](tickets/scenarios.md) and take **HD-101**. Work on a personal Windows computer or Windows 11 VM. This first exercise works without administrator access or a Windows Server VM.
2. Copy the [ticket form](.github/ISSUE_TEMPLATE/support-ticket.md) into your notes or create a GitHub Issue. If you use GitHub Issues, put this starter on the default branch, enable Issues, and open a ticket from the template. Use fictional names and omit raw output with personal identifiers.
3. Simulate the failed lookup, then repeat it using your usual resolver. Record the result of each command before deciding what failed. Write a two-sentence update the caller could understand.
4. Complete HD-102 through HD-106, then complete the identity and patch exercises. Use the review rubric below before closing any ticket.

## Lab setup

- **Base lab:** One Windows 11 PC or VM, Command Prompt or PowerShell, and a ticket log. Create a test folder and use practice files. Checkpoint VMs before making configuration changes.
- **Identity extension:** An isolated lab network, a Windows Server VM with Active Directory Domain Services and DNS, and a supported domain-join edition of Windows 11 such as Pro. Skip VM provisioning until the core tickets are underway. Use the identity runbook as a tabletop exercise if you lack a compatible environment and label it accordingly.
- **Patch exercise:** Python 3 and the fictional exports in `data/`. The script reads those CSV files and returns a go/no-go recommendation. It does not install updates or connect to devices.
- **Portfolio:** Publish the completed ticket notes, a redacted before/after example, an onboarding/offboarding record, and a patch decision. Keep credentials, recovery keys, device serials, and personal usernames out of the repository.

## Review rubric

Score each ticket from 0 to 2 on each item. A score of 2 means your notes let another technician repeat your work.

1. **Intake and priority** — Captured endpoint, symptom, impact, start time, and whether one user or multiple users are affected.
2. **Troubleshooting** — Recorded a baseline, tested one hypothesis at a time, and separated observed results from suspected causes.
3. **Change and escalation** — Chose a reversible, authorized action or handed off with enough evidence for the next technician.
4. **Verification** — Repeated the user's workflow and recorded the outcome or clearly identified what is still blocked.
5. **Communication** — Wrote a plain-language user update and identified next ownership if unresolved.

Aim for 8/10 with concrete evidence. A ticket with no verification belongs in a pending or escalated state. Simulations can be closed only after verifying the part you actually simulated.

## References

- [GitHub issue template setup](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository)
- [Microsoft nslookup syntax](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup)
- [Microsoft WinGet install and package lookup](https://learn.microsoft.com/en-us/windows/package-manager/winget/install)
- [Microsoft AD DS installation](https://learn.microsoft.com/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-)
- [Microsoft Intune update rings](https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-update-rings)
