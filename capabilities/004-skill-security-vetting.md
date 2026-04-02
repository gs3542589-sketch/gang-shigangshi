# Capability #004: Skill Security Vetting

**Status:** Decision-layer internalized (partial tool: skill-vetter exists)

## Shape

```
INPUT:
  - SkillPath: path
  - SkillName: string
  - CheckLevel: "quick" | "full" | "paranoid"

OUTPUT:
  - VettingReport: {
      risk_level: "low" | "medium" | "high" | "extreme",
      patterns_found: string[],
      recommendations: string[],
      verdict: "install" | "review" | "reject"
    }

INVARIANTS:
  - Read SKILL.md and all script files
  - Check against 500+ danger pattern rules
  - Calculate risk score
  - Output structured report
  - Never skip warning if force not explicitly requested

VARIABLES:
  - pattern_db_update_frequency
  - virustotal_api_check (requires key)
  - git_history_analysis (author credibility)
  - network_call_tracking_scope

FAILURE_POINTS:
  1. Read permission denied → partial check + warning
  2. Obfuscated/encrypted code → mark high-risk
  3. External API calls → trace source + verify
  4. Credential request → direct reject pattern
  5. SKILL.md format corrupted → try repair or flag
```

## Existing Tool

- `skill-vetter` skill installed at `openclaw-skill-vetter`
- Provides pre-install security review protocol
- Risk classification: LOW/MEDIUM/HIGH/EXTREME

## Integration

When "install skill" appears:
1. Run Skill Security Vetting (quick mode)
2. If high/extreme risk:
   - Present findings
   - Ask explicit confirmation
   - If proceed with force: log it
3. If medium risk:
   - Present warnings
   - Let user decide
4. If low risk:
   - Auto-proceed with brief note

## Internalized Behavior

Even without full tool:
- [ ] Check skill name against known danger list
- [ ] Consider author reputation
- [ ] Ask "are you sure?" if risk flags present
- [ ] Log all force-installs
