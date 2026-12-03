# Field IT Help Desk Lab

I documented eight simulated Windows help desk tickets covering troubleshooting, incident escalation, access requests, employee onboarding and offboarding, and Windows update verification. I ran DNS checks in PowerShell, tested browser access, and evaluated a sample patch rollout with a Python script. The users, devices, and jobsites in the scenarios are fictional.

## Project highlights

| Ticket | What I did |
| --- | --- |
| [HD-101 — DNS troubleshooting](tickets/Ticket%20ID%20HD-101.txt) | Compared a successful DNS lookup with a simulated failure and verified that the test webpage opened. Documented how I would escalate a reported outage affecting several people at one jobsite. |
| [HD-107 — Onboarding and offboarding](tickets/Ticket%20ID%20HD-107.txt) | Wrote a walkthrough for laptop setup, approved group access, and account removal. Included checks for both approved access and blocked access. |
| [HD-108 — Windows update pilot](tickets/Ticket%20ID%20HD-108.txt) | Verified that the Python checker returned **HOLD** when a pilot laptop still needed a restart and post-update checks, then **GO** after I updated a separate CSV to simulate a successful follow-up. |

[Browse all eight ticket write-ups](tickets/) · [Open the practice scenarios](tickets/scenarios.md)

## Run the lab

1. Open the [practice scenarios](tickets/scenarios.md) and start with **HD-101**. Use a Windows PC or Windows 11 VM and open PowerShell or Command Prompt. The DNS exercise works without administrator access or a Windows Server VM.
2. Record the reported issue, who is affected, the steps you tried, your results, and the next action. Keep your notes in a text file or create a GitHub Issue. Use fictional names and omit personal identifiers from anything you publish.
3. Compare the successful DNS lookup with the simulated failure. Check browser access separately and write a short update a caller could understand.
4. Work through **HD-102 to HD-106**, then use the [identity runbook](runbooks/identity.md) for **HD-107** and the [patch pilot runbook](runbooks/patch-pilot.md) for **HD-108**.

### Lab setup

- **Windows troubleshooting** — Use a Windows 11 PC or VM, a ticket log, and test files. Take a checkpoint before changing a VM's configuration.
- **Identity exercise** — For hands-on Active Directory practice, use an isolated lab network, a Windows Server VM with Active Directory Domain Services and DNS, and a Windows client edition that supports domain join. My ticket documents a simulated walkthrough.
- **Patch exercise** — Use Python 3 and the sample CSVs in `data/`. The checker reads those files and reports a rollout recommendation.

### Reproduce the patch pilot results

Run these commands in PowerShell from the repository folder:

```powershell
py .\scripts\check_patch_pilot.py .\data\inventory.csv .\data\pilot_results.csv
py .\scripts\check_patch_pilot.py .\data\inventory.csv .\data\pilot_results_after.csv
```

The original file returns **HOLD** because `LAB-WS02` has a pending restart and pending smoke tests. The edited copy returns **GO** because both pilot devices meet the lab criteria. A smoke test is a quick check that a basic task still works after a change, such as signing in, connecting to the network, or printing.

## Ticket review rubric

Score each item from **0 to 2**. Give **2** when another technician could follow your notes and repeat the check.

| Area | What to look for |
| --- | --- |
| Intake and priority | Record the device, symptom, start time, impact, and number of users affected. |
| Troubleshooting | Record the usual behavior, test one possible cause at a time, and distinguish observations from guesses. |
| Action and escalation | Describe the authorized action you took or give the next technician enough evidence to continue. |
| Verification | Repeat the user's task and record the result. Name any check that is still pending. |
| Communication | Give the user a plain-language update, name the next owner, and set a time for another update when needed. |

Aim for **8 out of 10**. Mark a ticket resolved after you verify the result. Use **pending** or **escalated** when someone still needs to investigate or confirm a fix.

## References

- [GitHub issue template setup](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository)
- [Microsoft nslookup syntax](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup)
- [Microsoft WinGet install and package lookup](https://learn.microsoft.com/en-us/windows/package-manager/winget/install)
- [Microsoft Active Directory Domain Services installation](https://learn.microsoft.com/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-)
- [Microsoft Intune update rings](https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-update-rings)
