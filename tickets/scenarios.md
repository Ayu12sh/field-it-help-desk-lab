# Simulated ticket queue

Use **P1** for a site-wide or critical service outage with no workaround, **P2** for several affected people or a time-sensitive workflow with major disruption, and **P3** for a single user with limited impact or a workaround. These are lab definitions. Reassess after you learn the scope.

## HD-101 · Field laptop cannot open the scheduling site

**Caller:** “Wi-Fi says connected, but the scheduling site won't open. It worked yesterday.” Site lead asks you to restore access before a morning meeting.

**Set up:** Run `nslookup example.com` with your normal DNS resolver. Then run `nslookup example.com 127.0.0.1` to simulate sending a query to an unavailable resolver on a PC with no DNS service on loopback. This changes no network settings. If the normal lookup also fails, record your actual baseline and leave the exercise pending until you have a working comparison.

**Your task:** Draft three intake questions, including who else is affected. Run both lookups. Check whether a browser can load https://example.com using your normal configuration. Explain what the lookup tests establish and what remains unknown. If multiple people at the same site report the same issue, draft a handoff with the site, start time, scope, failing test, and next owner.

**Pass condition:** You distinguish one DNS query failing from an entire site outage. Verify the normal resolver and browser path separately. Your simulated fault is the query to loopback, so record that fact rather than claiming you fixed the laptop's DNS settings.

## HD-102 · PDF output is missing before a deadline

**Caller:** “I clicked Print. Nothing came out.”

**Set up:** Print a lab text file through Microsoft Print to PDF and cancel the save prompt. If Print to PDF is unavailable, use a tabletop run and record the limitation.

**Pass condition:** Identify the intended output and selected queue, check which step failed, retry using the intended destination, and open the PDF to verify its contents. Write a short user update. Explain how your next step would change if a shared physical printer affected three users.

## HD-103 · Approved app fails to install

**Caller:** “The deployment window closed. I still can't open the app.”

**Set up:** If WinGet is available, try an exact lookup for an invented ID using `winget show --id Lab.ExampleMissingPackage --exact`. Then use `winget search "7-Zip"` to find a real example package and `winget show --id 7zip.7zip --exact` to inspect it. An intentional bad lookup simulates a packaging error. Install a package only if you choose to add it to your own lab.

**Pass condition:** Save the exact error, explain why changing an ID differs from fixing an installation permission problem, and record the correct ID. If you install the example, open it and verify its version. If no app was installed, leave installation verification pending.

## HD-104 · Conference audio fails in one app

**Caller:** “The speaker works for notifications, but I can't hear a safety briefing.”

**Set up:** Play a test clip in a browser. Mute that browser in Windows Volume mixer while leaving system output enabled.

**Pass condition:** Check system vs. app scope, app volume, and output device in a logical order. Restore browser audio and replay the same clip. Write a step-by-step verbal explanation suitable for a phone call.

## HD-105 · Several site staff report the same symptom

**Inject:** Three fictional users at the same site report a scheduling service failure within ten minutes. A staff member at another site can still reach it. Lead users have an approved offline workaround.

**Pass condition:** Open one parent incident and cross-reference the other complaints. Record the shared scope, prioritize under the lab definitions, pass concise evidence to the network or service owner, and set a time for the caller's next update. Leave the incident escalated. This tabletop prompt has no verified root cause.

## HD-106 · A caller asks for another team's access

**Inject:** A caller says a worker can't open a team folder and asks you to copy a supervisor's permissions. The caller gives an asset ID but no approved access request. Use the [identity runbook](../runbooks/identity.md).

**Pass condition:** Distinguish an access request from a broken device. Verify the approved group and approver before granting access. Record a pending decision when that evidence is missing. After a simulated approved request, verify access to the intended resource and continued denial to a restricted test resource.

## HD-107 · New hire setup followed by a departure

Use the [identity runbook](../runbooks/identity.md). Capture one onboarding and one offboarding record. At offboarding, explain why a directory disable check alone cannot verify termination of all cloud sessions or offline access.

## HD-108 · Patch pilot needs a release decision

Use the [patch runbook](../runbooks/patch-pilot.md). Verify a qualified pilot can pass and that an unresolved restart, missing device, or incorrect build blocks wider rollout. Write a recommendation that a lead technician could act on.
