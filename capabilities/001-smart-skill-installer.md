# Capability #001: Smart Skill Installer

**Status:** Decision-layer internalized (tool pending)

## Shape

```
INPUT:
  - SkillName: string
  - Alternatives?: string[]
  - Flags?: { force?: boolean, retry?: number }

OUTPUT:
  - InstalledSkill: { name, version, path }
  - FailureReport: { reason, alternatives, safe_to_proceed }

INVARIANTS:
  - Only install to ~/.openclaw/workspace/skills/
  - Verify SKILL.md exists before accepting as installed
  - Register to clawhub list after install
  - Auto-retry on rate limit
  - Block high-risk VirusTotal skills unless force=true

VARIABLES:
  - retry_attempts: default=3
  - retry_interval: default=30s
  - force_flag: default=false
  - fallback_source: "github" | "direct"

FAILURE_POINTS:
  1. ClawHub rate limit → auto-retry queue
  2. Skill not found → search similar + prompt
  3. GitHub also not found → error + manual guide
  4. Disk full → cleanup + retry
  5. Permission denied → specific error code
```

## Usage Pattern

When user says "install X":
1. Run Smart Skill Installer decision process
2. Present alternatives if exact match not found
3. Warn about VirusTotal flags if any
4. Execute install with auto-retry
5. If all fail, provide GitHub search guide

## Internalized Behavior (No Tool Required)

Even without implementation, when "install skill" appears:
- [ ] Check for rate limit history
- [ ] Consider GitHub alternative
- [ ] Flag VirusTotal concerns
- [ ] Prepare retry strategy
