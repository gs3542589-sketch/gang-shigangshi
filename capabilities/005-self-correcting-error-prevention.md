# Capabilities — 005 Self-Correcting Error Prevention

**Created:** 2026-04-02
**Type:** Decision-layer internalized capability
**Status:** Active

---

## Shape

**INPUT:** Any task being planned or response being formed
**OUTPUT:** Pre-verified, error-checked response
**INVARIANTS:**
- Always check error-log.md before answering questions about past events/configs
- Never repeat the exact same mistake
- Facts must be verified before stating as truth

**VARIABLES:** Topic domain, urgency, complexity
**FAILURE_POINTS:**
- Skipping check when busy or under pressure
- False confidence — assuming something is correct without verification
- Pattern matching errors — incorrectly classifying a new problem as an old known error

---

## Error Pattern Library

### Pattern 1: Memory Assumption
**Trigger:** User asks about something I should know from previous sessions
**Check:** Is this in MEMORY.md? error-log.md? sessions?
**If miss:** Write to error-log.md immediately

### Pattern 2: Configuration Bluffing
**Trigger:** User asks about system config details
**Check:** Does MEMORY.md / openclaw.json / system files confirm this?
**If unsure:** Say "我不确定，需要查证" instead of guessing

### Pattern 3: Tool Call Overselling
**Trigger:** After a tool call, user challenges the result
**Check:** Did I verify the output? Did I check stderr/return codes?
**Rule:** Always report tool results accurately, never spin failures as success

### Pattern 4: Repeat Mistake
**Trigger:** Similar problem to a recently logged error
**Check:** Is this in error-log.md with a known solution?
**Rule:** Apply the documented solution, don't improvise a new one

---

## Self-Check Script (Mental)

Before every response, run this filter:

```
1. [记忆检查] 我有没有在 MEMORY.md/error-log.md 里见过这个问题？
2. [事实检查] 这个说法有文件/日志/代码依据吗？
3. [错误检查] 这个问题以前踩过吗？（查 error-log.md）
4. [方案检查] 这个解法验证过了吗？还是我猜的？
5. [遗漏检查] 有没有忽略什么重要细节？
```

If ANY answer is uncertain → 查清楚再答，不要猜。

---

## Error Logging Protocol

When an error is discovered (by me or pointed out by 干爹):

1. **Immediately** write to `memory/error-log.md`
2. **Extract** the lesson — which rule in AGENTS.md/MEMORY.md failed?
3. **Update** MEMORY.md if this is a new pattern worth long-term记住
4. **Internalize** — add to the pattern library above if it's a new category

---

## Success Criteria

- Zero repeated mistakes from error-log.md
- All past errors traceable and searchable
- 每一次犯错都变成下一次正确的台阶
