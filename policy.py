"""Offline observation planner; no OS, browser, network or credential access."""
import json

def next_observation(event, unique):
    if event == "commit": return "approval_and_review"
    if event == "uncertain_commit": return "verify_no_retry"
    if event == "blocked": return "stop"
    if event == "visual": return "visual_check"
    if event in ("navigation", "changed", "stale"): return "fresh_state"
    if event == "stable": return "target_check" if unique else "fresh_state"
    return "stop"

def simulate(events):
    result = dict(baseline_full_scan_count=1, optimized_full_scan_count=1,
                  target_checks=0, visual_checks=0, approval_reviews=0,
                  uncertain_result_checks=0, stops=0)
    for event, unique in events:
        decision = next_observation(event, unique)
        result["baseline_full_scan_count"] += 1
        key = {"fresh_state":"optimized_full_scan_count",
               "target_check":"target_checks", "visual_check":"visual_checks",
               "approval_and_review":"approval_reviews",
               "verify_no_retry":"uncertain_result_checks", "stop":"stops"}[decision]
        result[key] += 1
        if decision in ("stop","verify_no_retry"): break
    return result

if __name__ == "__main__":
    scenarios = {
        "stable_draft": [("stable",True),("stable",True),("stable",True)],
        "navigation_and_review": [("stable",True),("stable",True),("navigation",True),("commit",True)],
        "stale_and_blocked": [("stable",True),("stale",False),("blocked",False)],
    }
    print(json.dumps({k:simulate(v) for k,v in scenarios.items()},indent=2))
