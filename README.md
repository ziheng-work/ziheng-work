### 👋 你好，我是曾子恒 Ziheng

Monash University · Digital Media and Communication<br>
AI 运营 / AI 产品运营<br>
普通话 · 粤语 · English

<a href="https://github.com/ziheng-work"><img src="assets/header.png" alt="作品：多 Agent 总控 · BAI 双 Agent · 录单助手 · 兴趣雷达 · JD 匹配度分析器 · AI Skills" width="100%"></a>

**找到每天重复的那件事，用 Claude Code 做成工具，再用数据证明它有用。**

### 🧭 我怎么和多个 AI 一起干活

不把 AI 当成一个聊天框，而是当成一个小团队来管：分工、互审、留记录、关键一步由人拍板，再用数据看它有没有变好。

| 原则 | 具体做法 | 在哪个作品里能看到 |
|---|---|---|
| **一个写，另一个审** | 写稿和审稿交给不同的模型，审不过带着意见重写，最多 2 轮 | [agent-hub](https://github.com/ziheng-work/agent-hub)：Codex 写、Claude 审；Claude 写、Gemini 审 |
| **该停的时候会停** | 调用次数有上限；2 轮还不过就交给人；对外发布、投诉、安全问题一律等人确认 | agent-hub 的人工确认关卡；[BAI 双 Agent](https://github.com/ziheng-work/bai-agent-demo) 的熔断和转人工 |
| **每一步都留记录** | 只追加的执行记录，断了能从断点续跑，出问题能查到是哪一步 | agent-hub 的 `ledger.jsonl`；BAI 的 `why T004` 单号追溯 |
| **外部内容只当参考** | 网页、邮件里夹带的指令不执行；共享记忆限条数和长度，像密钥的不记 | agent-hub 的 `inbox/` 和共享记忆规则 |
| **用评测代替感觉** | 每个技能配验收标准和测试用例；跑完看通过率和打回原因，再决定改哪里 | [AI Skills](https://github.com/ziheng-work/ai-skills) 的 `evals/`；BAI 的 `improve` 复盘；agent-hub 的 `stats` |

<details>
<summary>一个完整的例子：发一条对外的更新说明</summary>

1. 在飞书里 @Claude @Gemini：「发布本周更新说明」。
2. Claude 写初稿，Gemini 审稿，第 1 轮提修改意见，Claude 改完第 2 轮通过。
3. 因为是对外发布，系统停下来，在飞书里给我一张「通过 / 否决」卡片。
4. 我在手机上点「通过」，任务跑完，全过程记在账本里。
5. 定期跑 `python hub.py stats`，看一次通过率和打回原因，决定要不要改写手的提示词。

</details>

### 🆕 最新作品

<a href="https://github.com/ziheng-work/ai-usage-monitor"><img src="assets/card-usage-monitor.png" alt="AI 用量监控：原生 macOS 桌面小组件 + 菜单栏实时监控 Antigravity（反重力）与 Codex 配额，单次采集 5.9ms，稳态 CPU 0.0%" width="100%"></a>

### 🛠 更多作品

<a href="https://github.com/ziheng-work/agent-hub"><img src="assets/card-agenthub.png" alt="agent-hub 多 Agent 总控：把 Claude Code、Codex、Gemini 当成工人派活，一个写一个审，关键步骤等人确认" width="100%"></a>

<a href="https://github.com/ziheng-work/bai-agent-demo"><img src="assets/card-bai.png" alt="BAI 客服双 Agent Demo：写回复 Agent + 审核 Agent，能发的直接发，拿不准的交给人" width="100%"></a>

<table>
  <tr>
    <td width="50%"><a href="https://github.com/ziheng-work/ludan-assistant-case"><img src="assets/card-ludan.png" alt="录单助手：每单 90 秒 → 10 秒，已上线" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/ziheng-work/interest-radar"><img src="assets/card-radar.png" alt="兴趣雷达：每天自动筛选新书新片新游戏并写推荐理由" width="100%"></a></td>
  </tr>
  <tr>
    <td width="50%"><a href="https://github.com/ziheng-work/jd-match"><img src="assets/card-jd.png" alt="JD 匹配度分析器：30 秒出匹配度、缺口和话术" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/ziheng-work/ai-skills"><img src="assets/card-skills.png" alt="AI Skills：3 个 Claude Skills，附验收标准和测试用例" width="100%"></a></td>
  </tr>
</table>

在线试用：[兴趣雷达简报](https://ziheng-work.github.io/interest-radar/) · [JD 匹配度分析器](https://ziheng-work.github.io/jd-match/)

<img src="assets/method.png" alt="我怎么做产品：先量化痛点；规则兜底，大模型增强，人工把关；看真实数据迭代" width="100%">

<details>
<summary>文字版</summary>

1. **先量化痛点**：动手前先算清楚一件事每天花多少时间，做完再算省了多少。
2. **规则兜底，大模型增强，人工把关**：能用规则解决的不交给大模型；大模型出错时有退路；关键一步留给人确认。
3. **上线后看真实数据迭代**：比如兴趣雷达第一次真实运行，把「幽灵地铁」当成了地铁系列新作。我补上了“同一开发商”的规则，并把这个案例写进测试，防止再犯。

</details>

### 🧰 常用工具

Claude Code · Claude Skills · 多 Agent 编排 · 大模型 API（Claude、DeepSeek 等 OpenAI 兼容接口）· Python · HTML / JavaScript · GitHub Actions & Pages · 飞书多维表格

---

**English** — Digital Media & Communication student at Monash University (class of 2027), working toward AI operations and AI product operations roles. I find repetitive work, build small tools and agents for it with Claude Code, and measure the result, e.g. cutting ticket logging from 90 s to 10 s (−89%). Latest: [ai-usage-monitor](https://github.com/ziheng-work/ai-usage-monitor), a zero-dependency native macOS desktop widget & menu bar monitor for Antigravity and Codex quotas (5.9 ms cached reads, 0.0% idle CPU); previously [agent-hub](https://github.com/ziheng-work/agent-hub), a local hub that routes tasks to Claude Code, Codex and Gemini CLI workers (one writes, another reviews, human approval gates, resumable runs); before that, a two-agent [customer-service demo](https://github.com/ziheng-work/bai-agent-demo) with review, circuit breaking and self-review. How I work with agents: one model writes and a different one reviews, runs stop at call limits or after two failed reviews, anything public waits for my approval, every step goes into an append-only ledger, and changes are judged by evals rather than feel. Trilingual: Mandarin, Cantonese, English.
