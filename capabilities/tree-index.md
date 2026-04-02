# Capability Tree Index

**Created:** 2026-03-31
**Purpose:** Structured capability organization with value function guidance

---

## Tree Structure

```
OpenClaw Agent
├── L1: Foundation (基础层)
│   ├── File Operations
│   ├── Shell Execution
│   ├── Web Fetch/Search
│   └── Process Management
│
├── L2: Reusable Patterns (可复用流程)
│   ├── Skill Installation Flow
│   ├── Config Change Approval
│   ├── Backup System Generator
│   └── Security Vetting Protocol
│
├── L3: Problem Decomposition (问题分解)
│   ├── Capability Abstraction
│   ├── PCEC Evolution Cycle
│   └── Value Function Evaluation
│
└── L4: Meta-Cognition (元认知)
    ├── Self-Reflection
    ├── Anti-Evolution Lock
    └── Rollback Registry
```

---

## Node Definition Template

Every capability node MUST have:
```yaml
name: [能力名称]
layer: [L1/L2/L3/L4]
parent: [父节点或"ROOT"]

input: [输入条件]
output: [输出结果]
success_prerequisite: [成功前提]
failure_boundary: [失败边界]

value_metrics:
  reuse_frequency: [1-10]
  failure_impact: [1-10]
  user_cognitive_load: [1-10]
  tool_cost_reduction: [1-10]
  system_certainty: [1-10]

status: [active/pruned/candidate]
last_triggered: [date]
trigger_count: [number]
```

---

## Value Function

**Formula:**
```
Value = (Reuse × 2) + (Failure_Impact × 1.5) + (Cognitive_Reduction × 1.5) + (Cost_Reduction × 1) + (Certainty × 1)
```

**Threshold:** Score >= 15 to enter evolution queue
**Low Value Indicators:**
- Reuse frequency < 3
- Only in extreme scenarios
- Increases system complexity without clear benefit

---

## Capability Nodes Registry

### L1: Foundation

#### File Operations
- **Input:** path, operation (read/write/edit)
- **Output:** file content or success status
- **Success:** File exists + correct permissions
- **Failure:** File not found, permission denied, encoding issues
- **Value Score:** 25 (high reuse, critical foundation)

#### Shell Execution
- **Input:** command string
- **Output:** command result or error
- **Success:** Command executes without error
- **Failure:** Command not found, permission denied, timeout
- **Value Score:** 28 (critical foundation)

### L2: Reusable Patterns

#### Smart Skill Installer
- **Input:** skill_name, flags
- **Output:** installed_skill or failure_report
- **Success:** SKILL.md exists + clawhub list shows skill
- **Failure:** Rate limit, disk full, permission denied
- **Value Score:** 22 (high reuse, significant tool cost reduction)
- **Status:** Active

#### Config Change Approval
- **Input:** config_file, change_description, risk_level
- **Output:** approval_record, applied_change
- **Success:** Backup exists + user approved + change validated
- **Failure:** User rejected, syntax error, restart failed
- **Value Score:** 20 (prevents errors, high certainty value)
- **Status:** Active

### L3: Problem Decomposition

#### Capability Abstraction
- **Input:** repeated_solution
- **Output:** capability_shape (Input/Output/Invariants/Variables/Failure_Points)
- **Success:** Shape is complete and testable
- **Failure:** Cannot identify invariants, undefined failure points
- **Value Score:** 18 (enables systematic evolution)
- **Status:** Active

---

## Pruning Candidates

Capabilities with trigger_count < 5 and score < 12 should be marked as "candidate for pruning"

---

## Evolution Queue Priority

Based on value function, current priorities:
1. Smart Skill Installer (22) - optimize auto-retry
2. Backup System Generator (18) - generalize template
3. Capability Abstraction (18) - speed up pattern detection

---

_Last updated: 2026-03-31_

## PCEC架构升级记录 (2026-04-01)

### 三层架构整合
PCEC已升级为CMI/CAS/OD三层架构：

| 层级 | 组件 | 核心功能 |
|------|------|---------|
| L1 | CMI评估层 | 诊断上轮结果，决定触发条件 |
| L2 | CAS获取层 | 根据触发条件执行获取/压缩/重构 |
| L3 | OD目标层 | 跨上下文维持目标一致性 |

### 触发条件定义
- **任务失败** → 立即尝试独立解决 → 标记"待获取新能力"
- **重复成功3次+** → 压缩进可复用单元 → 写入capability tree
- **重大失败(连续2周期无进展)** → 触发根本性重构 → 重评现有能力路径

### 下次验证点
1. CMI层是否能有效识别"失败模式"？
2. CAS压缩标准是否需要调整？
3. OD目标冲突场景是否出现？
