---
name: computer-use-fastlane
description: Use when operating an authorized desktop app, a connected Windows or Mac computer, or a browser UI, especially if repeated screen scans, snapshots, app discovery, or fixed delays make simple tasks slow. Reduce redundant observations without weakening permission, target, or result checks.
---

# Computer Use Fastlane

Optimize **time to first safe action**, not the number of safety checks. Use the existing authorized computer-control interface and follow its current instructions. This skill adds no permission, does not install a driver, and cannot override platform safeguards.

## The fast lane

1. **Identify one target and one outcome.** If the current window/tab and intended control are already established, reuse that context; otherwise perform one narrow discovery for the requested surface. Do not inventory unrelated apps or windows. Prefer a purpose-built connector if it can complete the requested operation and the user has not specified UI interaction.
2. **Gather only evidence needed for the next decision.** If an initial observation comes with a tool result, use it. For text-labeled controls, choose a unique semantic locator or accessibility element; use a screenshot or crop when visual layout, unlabeled controls, or ambiguity matters. Do not collect two representations of the same state by default.
3. **Act as soon as safe.** With a verified, unique target, perform the next authorized action directly. Group a short sequence of deterministic actions and their conditional checks in a single tool invocation when the interface permits it. Stop the batch at the first unexpected result. Do not group a consequential submit/send/purchase/delete with entry or review.
4. **Check the outcome once, at the right granularity.** For a reversible edit on an unchanged surface, read the relevant field or confirmation. For navigation, changed layout, stale control, wrong focus, modal, changed window or ambiguous target, obtain fresh state before acting. Use a condition-based wait if available; do not repeatedly poll or insert arbitrary sleeps when the interface already waits.
5. **Finish on evidence.** Verify the user's requested outcome through the application, not a successful click alone. Reuse the verified receipt rather than checking the same result again. If a required approval, challenge, denial, or uncertain irreversible result interrupts the flow, stop and follow the governing policy; never bypass it or blindly retry.

## Observation budget

| Situation | Next observation |
|---|---|
| Known stable target, expected reversible change | Narrow control/result check |
| Navigation, changed focus/layout, stale or ambiguous control | Fresh state scoped to target |
| Visual question or unclear unlabeled element | Screenshot/crop |
| Consequential action awaiting submission | Review exact action, destination and values; honor approval |
| Uncertain irreversible action | Verify outcome before any retry |
| Denial, challenge, unknown scope | Stop; follow applicable procedures |

A budget is a diagnostic, not a hard cap. Re-scan when a concrete change or missing fact justifies it. If two identical observations yield no new fact, name the missing fact and choose a narrower observation, wait for a specific signal, or report the blocker. Do not reuse stale numeric handles.

## Example

User wants to enter a draft title and body on a known publishing page, not publish. Observe the form once. Uniquely identify the title and body; enter them sequentially and read each field back when needed. In one permitted call, return a compact result showing both saved values and draft status. Stop before publish. If a dialog or page navigation appears, re-observe the new state. Never assume the draft was saved just because typing succeeded.

## Learn from runs

Record only task-neutral counters when useful: initial discovery, full observations, narrow checks, screenshots, actions, retries, total elapsed time and verified outcome. Avoid logging screen contents, private values, credentials or session information. Compare equivalent tasks and keep safety gates constant. Prefer a short, scoped improvement over another broad scan.

For a reproducible **synthetic** example, run `python3 scripts/policy.py` from the skill folder. This is an offline decision-policy demonstration, not a UI controller or an actual device performance claim.
