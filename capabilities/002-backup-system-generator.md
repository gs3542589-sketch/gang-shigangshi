# Capability #002: Backup System Generator

**Status:** Partially implemented (one-off script exists)

## Shape

```
INPUT:
  - SourceDir: path
  - BackupDir: path
  - Schedule?: { interval: duration | cron: string }
  - Format?: "zip" | "7z" | "tar.gz"
  - Retention?: number (versions to keep)

OUTPUT:
  - BackupScript: path
  - ScheduledTask?: task_name
  - FirstBackupResult: { success, path, size }

INVARIANTS:
  - Clean old backups of same type before new backup
  - Exclude runtime lock files (*.lock, *.jsonl.lock)
  - Script encoding: UTF-8 no BOM
  - Use schtasks for Windows compatibility
  - Log both success and failure

VARIABLES:
  - compression_level: default="Optimal"
  - exclude_patterns: default=["*.lock", "*.tmp", "Thumbs.db"]
  - filename_format: default="{name}_{timestamp}.{ext}"
  - notification: "none" | "log" | "email"

FAILURE_POINTS:
  1. Target disk full → cleanup + retry or alert
  2. Source dir missing → create empty backup or error
  3. Task creation fails → fallback to manual prompt
  4. Compression tool missing → fallback to zip or alert
  5. Backup timeout → split + alert
```

## Current Implementation

```powershell
# C:\Users\Administrator\backup-openclaw.ps1
# One-off script for .openclaw backup
# Needs generalization
```

## Generalization Needed

Transform to:
```bash
generate-backup-system --source <path> --target <path> --schedule "12h" [--format zip] [--retention 1]
```

## Internalized Behavior

When "backup" appears:
- [ ] Ask if this should be a reusable system
- [ ] Consider templatization
- [ ] Evaluate schedule needs
- [ ] Plan for failure handling
