# Computer Use Fastlane ⚡ | 电脑接管加速

A small, tool-neutral Agent Skill for faster **authorized** browser and desktop workflows. It reduces unnecessary full-screen observations, not required checks.

- Reuse the initial observation; avoid broad re-discovery.
- Use scoped checks for stable targets and refresh when the surface changes.
- Batch deterministic steps only where the tool permits.
- Preserve approval, destination, focus, and final outcome verification.
- No background monitoring, credential access, CAPTCHA bypass, driver, or network calls.

## Install

Download and extract [computer-use-fastlane.zip](computer-use-fastlane.zip), then copy the enclosed `computer-use-fastlane/` folder into your agent's supported skills directory, then invoke `computer-use-fastlane`. Use your existing authorized computer-use interface; this skill does not grant access.

## Reproduce the offline policy test

```sh
python3 -m unittest -v test_policy.py
python3 policy.py
```

The standalone source files are also available for inspection: [SKILL.md](SKILL.md) and [policy.py](policy.py). Python 3 standard library only. Nine tests cover stable, navigated, ambiguous, visual, approval, uncertain, blocked and unknown cases. Results compare one full observation per event (baseline) to targeted checks/fresh state as appropriate:

| Synthetic scenario | Full scans baseline | Full scans optimized | Other checks retained |
|---|---:|---:|---|
| Stable draft | 4 | 1 | 3 targeted |
| Navigation + review | 5 | 2 | 2 targeted, 1 review |
| Stale + blocked | 4 | 2 | 1 targeted, stop |
| Total | 13 | 5 | 6 targeted, 1 review, 1 stop |

This is a reproducible **synthetic** count, not measured real-device speed, token savings, or model-training results. Actual latency depends on the tool, app, network and user approvals. Compare the same workflow before and after, including verification and wall time.

## 中文说明

电脑接管时，让 AI 少扫、快做、精准验收。页面稳定时只核对必要的字段；切页、焦点变化、弹窗或目标不明确时重新检查。发布、支付、删除等仍须遵循授权和最终核验，不能为追求速度而省略。以上数字为离线模拟，真实 Windows 操作耗时尚未完成对照测试。

## Related work

- [agent-browser](https://github.com/vercel-labs/agent-browser): compact browser element references.
- [Playwright actionability](https://playwright.dev/docs/actionability): element-level readiness checks.
- [Agent Skills format](https://agentskills.io/specification).

The skill is an independent workflow layer, not a replacement for these projects or a fork of their instructions.
