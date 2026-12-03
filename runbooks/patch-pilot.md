# Patch pilot and rollout decision

**Scenario:** Two Windows endpoints are in a fictional pilot. One reached the expected build and is ready. The other reached the same build and still needs a restart. A third endpoint is assigned to the later production group. Build values are synthetic.

## Procedure

1. Compare the approved pilot inventory against the reported endpoint results.
2. Run from the project directory:

```powershell
python scripts/check_patch_pilot.py data/inventory.csv data/pilot_results.csv
```

3. Explain why a target build alone can be insufficient. Capture the hold decision, device owner, next reboot window, and post-reboot smoke tests. Smoke checks cover sign-in, network access, and a test print.
4. Copy the results CSV. In the copy, mark the pending restart false and the smoke tests passing only as a **simulated follow-up**. Rerun the gate. Then try a missing pilot row, a stale build, an unknown status, and a failed smoke test one at a time.
5. Compare the two reports. Record what you would tell the rollout owner. A GO from the script indicates that the supplied evidence passes the lab criteria. The rollout owner would still authorize expansion.

## Input fields

- Inventory has `device_id,ring,target_build`. Rings are `pilot` or `production`.
- Results have `device_id,observed_build,restart_pending,smoke_test`.
- Builds are exact version strings for this exercise, restart is `true` or `false`, and smoke test is `pass`, `fail`, or `pending`. Invalid inputs fail closed.
- Exit status 0 means GO, 1 means HOLD, and 2 means input error. Results only cover the provided lab snapshots.
