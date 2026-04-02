# Capability Rollback Registry

**Created:** 2026-03-31
**Purpose:** Track stable versions, evolution hypotheses, and rollback conditions

---

## Rollback Log

### Capability: Smart Skill Installer (技能安装器)
**Status:** Active (v1)
**Previous Stable:** N/A (first version)
**Evolution Hypothesis:** 自动重试比手动等待更高效
**Rollback Condition:** If retry success rate < 80% after 10 attempts → disable auto-retry
**Activated:** 2026-03-31 10:20

---

## Rollback Protocol

When rolling back:
1. Identify capability name
2. Restore previous stable version from registry
3. Update this log with rollback timestamp
4. Analyze why evolution failed
5. Update evolution hypothesis for next attempt

---

## Stable Capability Index

| Capability | Stable Version | Last Updated | Status |
|-----------|---------------|--------------|--------|
| Smart Skill Installer | v1 | 2026-03-31 | Active |
| (add new entries here) | | | |

---

_Last updated: 2026-03-31_
