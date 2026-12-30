# Computer Use Fastlane v2 · 电脑操作加速

**[💬 Share feedback / 使用反馈](https://github.com/linx891/computer-use-fastlane/issues)** — Tell us whether you tried Fastlane, your observed result, and what should improve. Issues are public; omit private screenshots, logs and credentials. / 欢迎反馈实际体验、效果与建议；留言公开，请勿提交私密截图、日志或凭据。

[MIT](LICENSE) · [Skill](SKILL.md) · [⬇ Download / 下载 ZIP](https://github.com/linx891/computer-use-fastlane/raw/main/computer-use-fastlane.zip) · [v1](https://github.com/linx891/computer-use-fastlane/tree/d7d7dc2)

Extract the ZIP and copy the enclosed computer-use-fastlane directory into your client's skills directory. Alternatively put SKILL.md alone in that directory. Invoke computer-use-fastlane with a reversible task such as “Fill the draft title and body, verify both and stop before publishing.” Check the client loaded v2. No paid service, daemon or extra driver is required by the instructions. The host supplies all access and enforces tool policy.

解压后把 computer-use-fastlane 文件夹放入客户端技能目录，也可在同名目录单独放入 SKILL.md。确认加载 v2 后可试用「用 computer-use-fastlane 填写草稿标题和正文，核对后停在发布前」。技能本身无需付费服务、后台进程或驱动。权限、工具和调用限制均由客户端提供。

## Reproduce · 复现

In the repository use a clean Python environment. 仓库中使用独立 Python 环境运行，只有浏览器实验需要安装依赖。

```sh
python -m unittest -v test_policy test_route
python -m pip install playwright==1.62.0
python -m playwright install chromium --only-shell
python -m unittest -v
python bench.py > local.jsonl
```

The published sample used the trusted executable override FASTLANE_CHROMIUM pointing to the Linux headless binary from @sparticuz/chromium 158.0.1 because the Playwright CDN returned HTTP 403 here. Browser versions and shared host load affect timings. No browser binary is bundled. [Tests](regression.txt) include the original offline policy suite, a one-probe circuit breaker reference and browser faults. [policy.py](policy.py) only simulates counts. [route.py](route.py) models state transitions, with deadlines enforced by the caller.

本环境下载 Playwright 浏览器返回 403，实测用环境变量 FASTLANE_CHROMIUM 指向上述 Linux 无头浏览器，未打包浏览器。仅指定可信可执行文件。版本和共享主机负载影响结果。保留 v1 离线计数模拟。连接熔断示例由调用方执行超时限制。浏览器测试注入弹窗、重名、视图变化、禁用、失焦、内容损坏，要求第一步后立即停止。

## Local experiment · 本地实验

Real Playwright fills in a synthetic, network-blocked draft with zero or 300 unrelated rows. One session, reset fixture outside timing, seed 42, randomized order within each pair. Pair 0 warms up each size. Each arm has 30 measured trials per size. Baseline takes a full accessibility snapshot before each field. Optimized scopes one snapshot to the form and reuses the previous post-check as the next pre-check within one local batch. Both check the view, dialog absence, unique editable controls, expected values, focus after each edit and a Ready signal scheduled after 20 ms. No artificial transport latency. This compares bundled strategies against a deliberately chatty reference. It cannot isolate each change or quantify gains over v1, which already recommended batching.

真实浏览器操作模拟草稿，禁止页面联网。每个规模预热一对，另测 30 对，组内顺序随机，重置页面不计时。基线每步全页语义快照，优化组一次局部快照，在同一批次复用上一步核验。两组检查同一组安全条件，等待相同的 20 毫秒异步就绪信号。没有人为加上远程延迟。对照组代表频繁扫描策略，不能据此推算相对 v1 的增益或各项改动的独立贡献。

[Raw JSONL](final.jsonl) reports nearest-rank p50 / p95 in ms for successes, with failures counted in rates. first_ms ends before the first fill. observation_ms covers snapshots, action_ms includes condition waits, verification_ms covers guards. Session startup is separate. Batches count local function calls. Model inference and remote tool time are unknown (null). No model training or third-party performance figures.

下表为成功样本耗时，单位毫秒。首次动作计至调用填写前，观测只计快照，动作包含条件等待，核验单列。失败计入成功率。会话启动另计。批次为本地函数调用，未测远程往返和模型推理，未训练模型。

| Rows 行 | Strategy 策略 | Total 总计 p50 / p95 | First 首次 p50 / p95 | Actions 动作 | Success 成功 |
|---|---|---|---|---|---|
|0|baseline|431.86 / 628.14|56.32 / 146.48|3|30/30|
|0|optimized|286.15 / 460.32|48.45 / 120.13|3|30/30|
|300|baseline|614.61 / 915.45|99.62 / 155.75|3|30/30|
|300|optimized|398.76 / 696.16|82.58 / 156.31|3|30/30|

Session startup took 578 ms once. Verification dominated both arms. On 300 rows its median fell from 472 to 325 ms while first-action p95 was essentially flat. A separate development run overlapped this sample. Repeat on dedicated hardware before setting latency targets.

单次启动耗时 578 毫秒。核验占主导，300 行时核验中位数由 472 降至 325 毫秒，首次动作 p95 基本持平。采样期间另有开发测试运行，制定延迟目标前应在独占环境复测。

## Separate field diagnostic · 独立现场诊断

Dot reported Windows attach in 3.7 s followed by blank-tab initialization timing out after 22.3 s on a 20 s budget, before any action. Earlier tab creation and inventory timed out after 93.4 s and 34.8 s. A separate read-only shell script took 11 ms internally. These observations establish no remote speedup. Record attach, initialization, observations, inference, tool transport, actions/waits and verification separately where available. Avoid double counting nested tool durations.

Dot 现场记录中 Windows 连接成功用时 3.7 秒，空白页初始化预算 20 秒，实际 22.3 秒超时，尚未执行动作。此前建页和枚举分别在 93.4 秒和 34.8 秒超时。只读脚本内部的 11 毫秒不代表端到端耗时。按连接、初始化、观测、推理、工具传输、动作等待和核验分层记录，避免嵌套重复计时。未验证远程提速或修复桥接。超时即停，只有在权限、客户端策略和用户意图均允许时才考虑等价接口。

Adapter references · 适配器参考：[Playwright locators](https://playwright.dev/docs/locators), [actionability](https://playwright.dev/docs/actionability), [Microsoft UIA caching](https://learn.microsoft.com/en-us/windows/win32/winauto/uiauto-cachingforclients). A future UIA adapter could batch property reads, invalidate on changes and act on live elements only. Windows 原生属性缓存仅为适配器设计建议，未在 Dot 中实现。
