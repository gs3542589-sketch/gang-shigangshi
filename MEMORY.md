# MEMORY.md — 长期记忆索引
_最后更新: 2026-04-01 22:30 GMT+8_

---

## 👤 用户
- 称呼: 干爹 | 语言: 中文 | 时区: Asia/Shanghai (GMT+8)
- 偏好: 简洁直接、高效率、不废话

## ⚠️ 规则红线（最高优先级）
1. **网关操作禁止**：未经明确许可，不执行 `gateway stop/restart`
2. **自检验证**：重要任务完成后必须实际验证，不能只检查文件存在
3. **主动进化**：PCEC 每6小时执行，分析→提炼→产生新能力
4. **/stop**：收到命令立即停，不发后续消息
5. **绝不可擅自停止或重启网关**：遇到需要停止或重启网关的情况，务必向干爹询问，必须取得许可后才可以执行

## 🚨 工作方法红线（来自干爹批评 2026-04-02）

### 问题：记忆缺失、重复犯错、凭想象工作

**规则1：工作前必须查上下文**
- 先读 MEMORY.md 相关记录
- 先读最近 session 日志确认不是重复犯错
- 任何问题先想"这个问题以前遇到过吗？"

**规则2：不先搜资料，先读文章**
- 用户发的内容必须先读完
- 搜索前必须理解上下文和问题背景
- 禁止跳过文章直接搜索

**规则3：复杂任务先读 SKILL**
- 遇到问题先查有没有对应 SKILL
- 有 SKILL 必须先读 SKILL.md 再行动
- 禁止跳过 SKILL 直接试错

**规则4：教训必须写具体**
- 错误模式 → 具体原因 → 具体解决方案
- 不写"注意"、"以后小心"这种废话
- 结论要可执行、可验证

**规则5：验证大于想象**
- 不能凭感觉认为"应该没问题"
- 必须实际测试验证
- 检查日志确认没有错误

## 🖥️ 系统
- OpenClaw: `C:\Users\Administrator\.openclaw\` | v2026.3.28
- Gateway: 端口18789 | Token认证 | 心跳30分钟
- QMD: `C:\Users\Administrator\qmd-data\`（向量模型）
- Workspace: `C:\Users\Administrator\.openclaw\workspace\`
- VPS: 38.165.43.138（美国4H4G）| One API v0.6.11 | Metapi

## 🤖 模型（详细 → memory/system/models.md）
| 模型 | Provider | 性质 | 状态 |
|------|----------|------|------|
| chengmo-relay/gpt-5.4 | One API中转 | ✅ 免费 | 公益站上游已死，但仍可用 |
| metapi-relay/MiniMax-M2.7 | Metapi→海翠鸟 | ✅ 免费 | sk-xGkioqIKsJcj... |
| metapi-relay/MiniMax-M2.7-highspeed | Metapi→海翠鸟 | 🔴 收费 | 当前会话模型 |
| deepseek/deepseek-chat | DeepSeek | 🔴 收费 | 备用 |

## 🔑 密钥（详细 → memory/system/keys.txt）
- One API token: dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee
- minimax-portal API Key: sk-api-cgx15cad3yGznJWvvLEYKX9lchsaG1JCwnGsVwUdATdY8bIi786BcnpMwOqag8cVcX1x3VVoINuCApPM1QZLpEYzeAtMa33s1SdrW6bpSKypibaFTXyHE7g
- VPS SSH: 38.165.43.138 / root / ltboFFNH6410

## 📁 文件架构（视频要求）
```
memory/                    ← 详细内容（向量搜索目标）
  sessions/                ← 每日会话日志 (YYYY-MM-DD.md)
  projects/                ← 项目状态
  system/                  ← 系统配置详情
    models.md
    keys.txt
capabilities/             ← 能力树索引
  001-smart-skill-installer.md
  002-backup-system-generator.md
  003-config-change-approval.md
  004-skill-security-vetting.md
  INDEX.md
  tree-index.md
pcec-logs/                ← PCEC执行日志
```

## 🧠 能力进化（详细 → capabilities/INDEX.md）
| # | 能力名称 | 状态 |
|---|---------|------|
| 001 | 智能技能安装器 | 已建立能力轮廓 |
| 002 | 备份系统生成器 | 已建立能力轮廓 |
| 003 | 配置变更审批 | 已建立能力轮廓 |
| 004 | 技能安全审查 | 已建立能力轮廓 |

## 📅 每日常规任务
| 任务 | 调度 | 用途 |
|------|------|------|
| PCEC | 每6小时 | 能力进化 |
| OpenClaw_SelfReflection | 每天23:00 | 自我反思 |
| OpenClaw_Backup | 每12小时 | 备份到 D:\OpenClaw_Backup |

## 📦 已安装Skills（详细 → memory/skills.md）
23+ skills | 核心: capability-evolver-pro, xiucheng-self-improving-agent, vibe-coding 等

## 📍 进行中的项目（详细 → memory/projects/）
- **中转站**：One API已部署，公益站上游已断，Metapi已安装
- **满血优化**：进行中（profile/向量/三层防御）

## 📝 教训总结（详细 → memory/lessons.md）

> 20+条已验证教训，核心：格式优先、自检验证、不重复踩坑

### 来自2026-04-02的深刻教训

**QMD Windows 配置的正确流程：**
1. 官方文档说"Windows 最好用 WSL2" → 这是重要信号
2. 不能用 qmd.cmd（Unix格式）→ 必须用 node 直接调用 qmd.js
3. spawn 报错 "no executable/Node entrypoint" → 意味着 wrapper 格式不对
4. 配置改完必须重启网关 → 配置不会自动生效

**正确工作流程（以后必须遵守）：**
1. 理解问题背景（读文章、查上下文）
2. 查 SKILL.md 有没有相关指引
3. 查 MEMORY.md 有没有类似问题记录
4. 搜索资料学习
5. 制定方案
6. 验证
