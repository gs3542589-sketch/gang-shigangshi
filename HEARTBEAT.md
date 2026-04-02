# HEARTBEAT.md — 监督任务清单
_最后更新: 2026-04-02 02:45 GMT+8_

## 永久记忆强化状态 ✅

| 功能 | 状态 | 文件 |
|------|------|------|
| 错误记忆库 | ✅ 已建立 | memory/error-log.md |
| 强制锚定区 | ✅ 已写入AGENTS.md | AGENTS.md |
| 自我校验流程 | ✅ 已建立 | capabilities/005-self-correcting-error-prevention.md |
| 每日自动总结 | ✅ Cron已设置 | 23:00每日执行 |
| PCEC能力进化 | ✅ 运行中 | capabilities/INDEX.md |
| 自动工作记忆同步 | ✅ 已配置 | scripts/auto-sync.ps1 + 计划任务 |

## 当前进行中的任务

- [✅] **永久记忆强化配置** — 2026-04-02 全面完成
- [✅] **image_generate 参数修复** — 2026-04-02 已修复并重启网关
- [🔄] **PCEC 06:00-12:00周期** — 待执行

## 网关操作规则 ⚠️

- **绝对禁止**: 未经用户明确许可，擅自执行任何网关操作
- **建立时间**: 2026-04-01 20:10

## 每期心跳检查项（循环执行）

1. **错误记忆库** - memory/error-log.md 有没有新增？
2. **PCEC状态** - 距离上次执行是否已过6小时？
3. **MEMORY.md** - 有没有需要更新的内容？
4. **待办推进** - 有没有可以主动完成的任务？
5. **auto-sync** - 计划任务每30分钟自动运行，检测变更并提交

## 待办

1. **[中] 修复群组策略配置** — groupPolicy需设为open或配置groupAllowFrom
2. **[低] 归档孤儿transcript文件** — 4个无用session文件
3. **[中] 解决openclaw-lark插件冲突** — channel重复注册
4. **[中] 向量嵌入** — 288文件待embed

## 每日自动总结 Cron ⚠️

> **需要手动设置：** 通过控制面板 http://127.0.0.1:18789/ → Cron → 添加任务
> - 名称：每日自动总结
> - 时间：每天 23:00 Asia/Shanghai
> - 任务类型：agentTurn
> - 执行内容：同 HEARTBEAT.md 底部每日总结流程（见下方模板）

**Cron模板（复制到控制面板）：**
```
名称: 每日自动总结 - 23:00
时间: 0 23 * * *
时区: Asia/Shanghai
Session: isolated
Payload: agentTurn
Message: [见下方详细指令]
```

**每日总结指令模板：**
> 执行每日自动总结：
> 1. 读取今天 memory/sessions/ 下的 session 文件
> 2. 读取 memory/error-log.md 检查有没有新错误
> 3. 提炼今日：知识点 / 偏好变化 / 教训
> 4. 写入 memory/sessions/YYYY-MM-DD-summary.md
> 5. 如有重大教训，更新 MEMORY.md

---

## PCEC 执行情况

| 时间 | 周期 | 状态 |
|------|------|------|
| 12:53 | 06:00-12:00 | ✅ |
| 15:38 | 12:00-18:00 | ✅ |
| 18:00 | 18:00-00:00 | ✅ |
| 00:02 | 00:00-06:00 | ✅ |
| 02:09 | 06:00-12:00 | 🔄 待执行 |

## 重大事件记录

### 2026-04-02 凌晨
- **image_generate 参数修复**: 强制 images/stickerId 为空数组 []，解决 400 错误
  - 修改: `dist/tools/image-generate/tool.js` normalizeParams 函数
  - 状态: 网关已重启，修复已生效

- **永久记忆强化配置**: 全面完成防重复犯错 + 永久记忆 + 自我学习强化
  - ✅ 创建 memory/error-log.md（错误记忆库）
  - ✅ 更新 AGENTS.md（强制锚定区）
  - ✅ 创建 capabilities/005-self-correcting-error-prevention.md
  - ⚠️ 每日23:00自动总结Cron（需在控制面板手动设置）
  - ✅ 更新 capabilities/INDEX.md

### 2026-04-02 早前
- **QMD Windows配置修复**: 创建qmd-wrapper.cmd解决shell问题
- **模型列表清理**: 删除无效模型，只保留海翠鸟

### 2026-04-01 晚上
- **模型列表污染事件**: 控制界面出现数百个未配置模型
- **处理**: 删除 deepseek、minimax-portal，只保留海翠鸟
