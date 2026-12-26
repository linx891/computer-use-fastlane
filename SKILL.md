---
name: computer-use-fastlane
description: Reduce time to verified outcomes in authorized browser and desktop tasks. Use for slow session setup, repeated observations and excessive tool turns.
---

# Computer Use Fastlane v2

Follow the client's documented interface, required first call, checks, terms and permissions. Never add a driver, launch an alternate browser to bypass controls, or bypass login, CAPTCHA, approval or denial.

1. **Route once.** Identify the requested surface, destination, reversible steps and observable receipt. Prefer an authorized equivalent connector or CLI only where policy and user intent permit. Reuse a valid session. Otherwise time attach and target initialization separately. Use the required entry point as the sole bounded probe per stage (client deadline, or request 20 s if configurable). No inventory as a health check.
2. **Break on timeout.** Stop calls to that route on timeout or disconnect. Report stage, elapsed time, last verified state and any uncertain effects. Resume only on a new readiness signal or explicit retry, checking for an existing tab/result first. An allowed equivalent route requires known effects and matching scope. Never route around an access challenge.
3. **Plan from one scoped observation.** Reuse returned state. Bind window/tab, relevant view, role and exact accessible name to each unique control. Use a crop for visual ambiguity where supported. Keep semantic descriptions only within this task. Re-resolve live controls and check destination, focus, actionability and expected prior values. Never guess coordinates.
4. **Execute locally where supported.** In one permitted call, run up to three deterministic reversible edits with a finite deadline. Otherwise take one step per call. After each, verify the expected delta and next target in the same call where allowed. Reuse this evidence while current. Use built-in actionability and condition waits. Never force clicks, sleep unconditionally or queue unchecked actions.
5. **Invalidate immediately** on navigation, redraw affecting targets, ambiguity, modal, changed focus/window or stale state. End the batch. For a transient missing signal allow one bounded read-only condition wait and one scoped refresh, then stop if unresolved. Never replay an uncertain action. Stop before consequential send, publish, delete, payment or permission changes for separate review and required approval.
6. **Finish on evidence.** Verify the requested outcome once. A filled field does not establish persistence. If measuring, retain only aggregate stage times, turns, action counts and outcome. Leave unavailable times unknown and never log user values.
