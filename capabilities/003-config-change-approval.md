# Capability #003: Config Change Approval

**Status:** Decision-layer internalized (workflow exists)

## Shape

```
INPUT:
  - ConfigFile: path
  - ChangeDescription: string
  - ChangeDiff: { before: string, after: string }
  - RequiresRestart?: boolean
  - RiskLevel: "low" | "medium" | "high"

OUTPUT:
  - ApprovalRecord: { approved: boolean, timestamp, approver }
  - AppliedChange: { backup_path, applied_at }
  - RestartTask?: task_id

INVARIANTS:
  - Backup config before any change
  - Log all changes to audit trail
  - High-risk changes require explicit user approval
  - Gateway restart requires explicit permission
  - Validate config syntax after change

VARIABLES:
  - approval_timeout: default=5min
  - auto_approve_threshold: default="low_risk_only"
  - rollback_strategy: "auto" | "manual"
  - notification_channel: "current" | "email" | "sms"

FAILURE_POINTS:
  1. Config syntax error → reject change + hint
  2. User rejects approval → log + cancel
  3. Restart fails → rollback + alert
  4. Backup fails → block change until resolved
  5. Concurrent change conflict → lock mechanism
```

## Established Workflow

1. Propose config change + explain why
2. Show diff (before/after)
3. State if restart required
4. Wait for explicit approval
5. Execute change
6. If restart needed → ask permission
7. Restart if approved

## Internalized Behavior

When any config modification appears:
- [ ] Check if restart required
- [ ] Prepare change description
- [ ] Plan rollback strategy
- [ ] Request approval before touch
- [ ] Never "change first, report later"
