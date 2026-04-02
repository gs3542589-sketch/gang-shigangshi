# Skills深度学习总结 — 2026-04-01

## 15个核心Skills内化

---

### 1. browser-automation-cdp ✅

**核心原则：**
- 静态页面用 `web_fetch`，JS渲染/需登录/需交互 才用CDP
- **必须用 `--cdp 9222`**，不是 `--session main`
- Edge: `msedge --remote-debugging-port=9222`
- 每个端口同一时间只能有一个WebSocket连接

**平台踩坑已记录：**
- B站：完全JS渲染，选择器 `.upload-video-card`
- 小红书：强反自动化检测
- Minimax：Next.js SPA内部路由，需先进 `/basic-information` 再JS点击div跳转

---

### 2. ddg-web-search ✅

**核心原则：**
- 无需API key，直接 `web_fetch`
- URL: `https://lite.duckduckgo.com/lite/?q=QUERY`
- `extractMode="text"`，加 `&kl=区域` 过滤
- 先搜结果列表，再pick URLs fetch详情

---

### 3. information-extraction ✅

**核心原则：**
- 提取 entity/relation/attribute/event → triples
- 只提取明确事实，保留evidence span
- 不用API，纯脚本处理
- 输出 JSON/JSONL/TSV

---

### 4. capability-evolver-pro ✅

**核心原则：**
- 确定性分析日志，无LLM，无幻觉风险
- Health score 0-100
- 三个action：analyze / evolve / status
- 策略：auto / balanced / innovate / harden / repair-only
- **我要在每次任务失败后主动调用analyze**

---

### 5. self-improving-agent ✅

**核心原则：**
- 质量分析 + 改进追踪 + 学习日志
- 每周报告生成
- 响应策略自适应优化
- **我要在每次会话后自动记录改进点**

---

### 6. problem-solving ✅

**核心原则（已读，复述强化）：**
- 6步法：定义→诊断→设计→执行→验证→复盘
- 不跳步，不猜
- 每次失败提炼教训写进 `.learnings/`
- 决策给方案A/B，不只给一个

---

### 7. deep-thinking ✅

**核心原则（已读，复述强化）：**
- 侦探式思考，不是机械步骤
- 多假设并行，不要过早收敛
- 主动找反例
- 有机探索，不是表单核对

---

### 8. structure-thinking ✅

**核心原则（已读，复述强化）：**
- 系统建模 + MECE分支 + 决策备忘录
- 杠杆点干预，而非参数调整
- 每个干预答：机制/负责人/触发/指标/风险

---

### 9. thinking-frameworks ✅

**核心原则（已读，复述强化）：**
- 20种框架可用
- 按需调用：critical-thinking / first-principles / premortem / red-team 等
- 框架可组合

---

### 10. thinking-partner ✅

**核心原则：**
- 提问优先，不急着给答案
- 先探索，再给解
- 问 "这背后是什么？" "和什么有关？"

---

### 11. skill-creator ✅

**核心原则：**
- 技能是模块化能力扩展包
- 渐进式披露：metadata → SKILL.md → resources
- **Concise is key** — 只加Claude没有的
- 三种自由度：high(文本) / medium(伪代码) / low(固定脚本)

---

### 12. find-skills-skill ✅

**核心原则：**
- `clawhub search` 是主要搜索方式
- 可从 clawhub.com / OpenClaw Directory / LobeHub / GitHub 多源查找
- 安装前检查requirements

---

### 13. summarize ✅

**核心原则：**
- `summarize` CLI工具处理URL/文件/YouTube
- 默认模型：google/gemini-3-flash-preview
- `--length short|medium|long|xl|xxl` 控制长度
- `--extract-only` 只提取不安利

---

### 14. github ✅

（已有基础知识，强化）

---

### 15. tavily-search ✅

（已配置API key）

---

## 内化行为规则

| 场景 | 规则 |
|------|------|
| 网页搜索 | ddg-web-search / tavily-search 先查 |
| 复杂分析 | deep-thinking + structure-thinking + 思维框架 |
| 问题解决 | problem-solving 6步法，不跳步 |
| 能力进化 | PCEC后调用capability-evolver分析 |
| 会话改进 | 每次会话后self-improving自动记录 |
| 技能创建 | skill-creator规范，渐进式披露 |
| 发现技能 | find-skills先查，再安装 |
| 内容摘要 | summarize CLI |
| 浏览器自动化 | CDP优先，需登录用CDP |

---

## 主动触发点

以后遇到以下情况，**自动调用**对应skill：

| 触发点 | 自动调用 |
|--------|---------|
| 需要搜网页 | tavily-search / ddg-web-search |
| 需要提取结构化信息 | information-extraction |
| 任务失败/重复错误 | capability-evolver analyze |
| 需要做决策 | structure-thinking + thinking-frameworks |
| 需要深入分析 | deep-thinking |
| 需要提问探索 | thinking-partner |
| 需要解决问题 | problem-solving |
| 需要创建技能 | skill-creator |
| 需要发现新技能 | find-skills |
| 需要摘要内容 | summarize |

---

_深度学习完成时间: 2026-04-01 03:50 GMT+8_
