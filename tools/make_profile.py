import sys, base
from pathlib import Path
from base import text, rect, svg, badge, arrow, INK, MUTED, LINE, BLUE, PURPLE, GREEN, AMBER, FONT
base.OUT = Path(__file__).resolve().parent.parent / "assets"
base.OUT.mkdir(exist_ok=True)
save = base.save
TEAL = "#0d9488"

def header():
    b = [f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f172a"/><stop offset="1" stop-color="#1e3a8a"/></linearGradient></defs>',
         '<rect width="1200" height="300" rx="20" fill="url(#g)"/>',
         text(64, 104, "多 Agent 总控 · BAI 双 Agent · 录单助手", 34, "#fff", 800),
         text(64, 152, "兴趣雷达 · JD 匹配度分析器 · AI Skills", 34, "#fff", 800),
         text(64, 206, "找到每天重复的那件事，用 Claude Code 做成工具，再用数据证明它有用", 17, "#cbd5e1"),
         text(64, 250, "莫纳什大学 数字媒体与传播 · 2027 届 · 普通话 / 粤语 / English", 15, "#94a3b8")]
    stats = [("−89%", "录单提效·已上线"), ("7", "开源作品"), ("3", "工作语言")]
    for i, (big, small) in enumerate(stats):
        x = 790 + i * 132
        b += [f'<rect x="{x}" y="96" width="118" height="112" rx="14" fill="#ffffff" opacity="0.08"/>',
              text(x + 59, 150, big, 24 if len(big) > 4 else 32, "#fff", 800, "middle"),
              text(x + 59, 184, small, 12, "#bfdbfe", 400, "middle")]
    save("header", svg(1200, 300, b, bg="#0f172a"))

def featured():
    b = [rect(2, 2, 1196, 316, "#ffffff", BLUE, 18, 2.5),
         badge(36, 30, "Agent", BLUE, 70), text(120, 51, "BAI 客服双 Agent Demo", 26, INK, 800),
         text(36, 96, "让企业的 AI 替品牌回答客户：一个 AI 写回复，另一个 AI 审核，能发的直接发，拿不准的交给人", 17, INK),
         text(36, 126, "Python 零依赖 · 可接 Claude Code / Codex · 6 条测试覆盖正常问答、逼承诺、注入攻击、安全投诉", 14, MUTED)]
    steps = [("客户提问", "#f8fafc", LINE, INK), ("写回复 Agent", "#eff6ff", BLUE, BLUE), ("审核 Agent", "#f5f3ff", PURPLE, PURPLE)]
    for i, (s, fill, stroke, col) in enumerate(steps):
        x = 36 + i * 220
        b += [rect(x, 160, 180, 64, fill, stroke, 12, 2), text(x + 90, 198, s, 17, col, 700, "middle")]
        b.append(arrow(x + 184, 192, x + 214, 192))
    b += [rect(696, 150, 200, 38, "#f0fdf4", GREEN, 10, 2), text(796, 175, "✓ 可以发出", 16, GREEN, 700, "middle"),
          rect(696, 198, 200, 38, "#fffbeb", AMBER, 10, 2), text(796, 223, "! 人工审批卡片", 16, AMBER, 700, "middle")]
    feats = ["审核把关：不乱承诺、不编造", "熔断：改 2 次不过就停", "防提示词注入", "账本回放 + 自动复盘"]
    for i, f in enumerate(feats):
        b.append(text(940, 170 + i * 28, "· " + f, 14, INK))
    b.append(text(36, 284, "查看项目 →", 15, BLUE, 700))
    save("card-bai", svg(1200, 320, b, bg="#ffffff"))

def agenthub():
    b = [rect(2, 2, 1196, 316, "#ffffff", TEAL, 18, 2.5),
         badge(36, 30, "多 Agent", TEAL, 88), text(138, 51, "agent-hub 多 Agent 总控", 26, INK, 800),
         text(36, 96, "把 Claude Code、Codex、Gemini 三个命令行 Agent 当成“工人”来派活：一个写、另一个审", 17, INK),
         text(36, 126, "Python + PyYAML · 离线 mock 演示 · 29 项测试通过 · 可在飞书 / Slack 里 @ 工人派活", 14, MUTED)]
    steps = [("任务", "#f8fafc", LINE, INK), ("写的工人", "#eff6ff", BLUE, BLUE), ("审的工人", "#f5f3ff", PURPLE, PURPLE)]
    for i, (s, fill, stroke, col) in enumerate(steps):
        x = 36 + i * 220
        b += [rect(x, 160, 180, 64, fill, stroke, 12, 2), text(x + 90, 198, s, 17, col, 700, "middle")]
        b.append(arrow(x + 184, 192, x + 214, 192))
    b += [rect(696, 150, 200, 38, "#f0fdf4", GREEN, 10, 2), text(796, 175, "✓ 完成并推送", 16, GREEN, 700, "middle"),
          rect(696, 198, 200, 38, "#fffbeb", AMBER, 10, 2), text(796, 223, "! 等人确认", 16, AMBER, 700, "middle")]
    feats = ["审不过带意见重写，最多 2 轮", "每任务最多调用 8 次", "账本断点续跑", "外部内容防注入"]
    for i, f in enumerate(feats):
        b.append(text(940, 170 + i * 28, "· " + f, 14, INK))
    b.append(text(36, 284, "查看项目 →", 15, TEAL, 700))
    save("card-agenthub", svg(1200, 320, b, bg="#ffffff"))

def usage_monitor():
    SKY = "#0284c7"
    b = [rect(2, 2, 1196, 316, "#ffffff", SKY, 18, 2.5),
         badge(36, 30, "最新", SKY, 60), text(110, 51, "AI 用量监控 · macOS 桌面小组件", 26, INK, 800),
         text(36, 96, "贴在 Mac 桌面壁纸层的原生监控卡片：实时显示 Antigravity（反重力）与 Codex 剩余配额与重置倒计时", 17, INK),
         text(36, 126, "Objective-C + AppKit 原生零依赖 · 纯本地只读 0 网络请求 · 单次采集 5.9ms（提速 15×）· 稳态 CPU 0.0%", 14, MUTED)]
    steps = [("本地只读日志", "#f8fafc", LINE, INK), ("mtime 增量缓存", "#eff6ff", SKY, SKY), ("桌面层小组件", "#f0fdf4", GREEN, GREEN)]
    for i, (s, fill, stroke, col) in enumerate(steps):
        x = 36 + i * 220
        b += [rect(x, 160, 180, 64, fill, stroke, 12, 2), text(x + 90, 198, s, 17, col, 700, "middle")]
        b.append(arrow(x + 184, 192, x + 214, 192))
    b += [rect(696, 150, 200, 38, "#eff6ff", SKY, 10, 2), text(796, 175, "桌面毛玻璃卡片", 16, SKY, 700, "middle"),
          rect(696, 198, 200, 38, "#f0fdf4", GREEN, 10, 2), text(796, 223, "菜单栏 AG · CX", 16, GREEN, 700, "middle")]
    feats = ["3 秒实时同步，不挡任何窗口", "自由拖拽记忆位置 + 紧凑模式", "5h / 7天窗口过期自动重置", "一键编译安装 + 开机自启"]
    for i, f in enumerate(feats):
        b.append(text(940, 170 + i * 28, "· " + f, 14, INK))
    b.append(text(36, 284, "查看项目 →", 15, SKY, 700))
    save("card-usage-monitor", svg(1200, 320, b, bg="#ffffff"))

def card(name, slug, problem, result, big, tags, color, status=None):
    b = [rect(2, 2, 596, 296, "#ffffff", LINE, 18, 2),
         f'<rect x="2" y="2" width="8" height="296" rx="4" fill="{color}"/>',
         text(34, 52, name, 24, INK, 800)]
    if status:
        b.append(badge(600 - 34 - (18 + 15 * len(status)), 30, status, color))
    b += [text(34, 92, problem, 15, MUTED)]
    if big:
        b += [text(34, 156, big, 40, color, 800), text(34, 192, result, 15, INK)]
    else:
        b += [text(34, 140, result[0], 18, INK, 700), text(34, 172, result[1], 15, INK)]
    b += [f'<line x1="34" y1="222" x2="566" y2="222" stroke="{LINE}" stroke-width="1.5"/>',
          text(34, 258, tags, 14, MUTED), text(566, 258, "查看 →", 15, color, 700, "end")]
    save(slug, svg(600, 300, b, bg="#ffffff"))

def method():
    steps = [("1", "先量化痛点", "动手前算清一件事每天花多少时间，做完再算省了多少"),
             ("2", "规则兜底，大模型增强，人工把关", "能用规则解决的不交给大模型；出错有退路；关键一步留给人"),
             ("3", "看真实数据迭代", "把真实运行里抓到的误判写进测试，防止再犯")]
    b = [text(600, 50, "我怎么做产品", 24, INK, 800, "middle")]
    for i, (n, t, d) in enumerate(steps):
        x = 30 + i * 390
        b += [rect(x, 80, 360, 150), f'<circle cx="{x+42}" cy="122" r="20" fill="{BLUE}"/>',
              text(x + 42, 129, n, 18, "#fff", 800, "middle"), text(x + 76, 129, t, 17, INK, 800)]
        words, line, lines = list(d), "", []
        for ch in words:
            line += ch
            if len(line) >= 20:
                lines.append(line); line = ""
        if line: lines.append(line)
        for j, l in enumerate(lines):
            b.append(text(x + 28, 172 + j * 26, l, 15, MUTED))
        if i < 2:
            b.append(arrow(x + 362, 155, x + 388, 155))
    save("method", svg(1200, 260, b))

header(); usage_monitor(); agenthub(); featured(); method()
card("录单助手", "card-ludan", "社媒支持团队每天在多个表格和系统间手动录单", "每单 90 秒 → 10 秒，已实际上线", "−89%", "飞书多维表格 · 大模型 API · PRD + 原型", GREEN, "已上线")
card("兴趣雷达", "card-radar", "想追的新书、新片、新游戏和打折散在各个平台", ("每天自动筛选 + 写推荐理由", "从豆瓣口味出发，误判写进测试"), None, "GitHub Actions · Pages · LLM", PURPLE, "在线可用")
card("JD 匹配度分析器", "card-jd", "每天看几十个 JD，逐个对照简历太耗时", ("30 秒出匹配度、缺口和话术", "37 个技能、140 种同义写法"), None, "HTML / JavaScript · GitHub Pages", AMBER, "在线可用")
card("AI Skills", "card-skills", "让大模型稳定地按我的标准干活", ("3 个 Claude Skills", "小红书写作 · JD 匹配 · 一页纸 PRD，附测试"), None, "Claude Skills · 验收标准 + 测试用例", TEAL)
print(sorted(p.name for p in base.OUT.iterdir()))
