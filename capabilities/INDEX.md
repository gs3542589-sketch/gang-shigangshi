# Capability Evolution Archive

**Established:** 2026-03-31
**Mode:** Capability-Driven Evolution

## Purpose

Transform one-off solutions into reusable capabilities. Each capability has:
- Abstracted Shape (Input/Output/Invariants/Variables/Failure Points)
- Implementation status (decision-layer internalized vs tool ready)
- Usage patterns and integration notes

## Capability Index

| # | Name | Status | Priority |
|---|------|--------|----------|
| 001 | Smart Skill Installer | Decision-layer internalized | P0 |
| 002 | Backup System Generator | Partially implemented | P1 |
| 003 | Config Change Approval | Decision-layer internalized | P1 |
| 004 | Skill Security Vetting | Decision-layer internalized | P0 |
| 005 | Self-Correcting Error Prevention | Active — error-log.md + self-check | P0 |
| 006 | QMD Memory Search | Tool-ready + deployed ✅ | P1 |

## Capability #005 — Self-Correcting Error Prevention

**Shape**
- INPUT: Any task or response being prepared
- OUTPUT: Pre-response self-verified answer
- INVARIANTS: Must check error-log.md before answering; must verify facts before claiming
- VARIABLES: Topic, urgency, complexity
- FAILURE_POINTS: Skipping the check under time pressure; false confidence in unverified claims

**Usage Pattern**
When any response is being formed:
1. Query: "Have I seen this error before?" → search memory/error-log.md
2. Verify: "Is this factually correct?" → check MEMORY.md, sessions, logs
3. Validate: "Could this be another case of [known error type]?" → error-log.md pattern match
4. If error found: consult solution in error-log.md before responding

**Internalized Behavior**
Even without tool:
- [x] Always do a quick error-pattern check in head before responding
- [x] When unsure, say "我不确定，查一下再说"
- [x] Never repeat the exact same mistake twice

## Capability #006 — QMD Memory Search

**Established:** 2026-04-02 11:25 GMT+8

**Shape**
- INPUT: Natural language query about OpenClaw memories
- OUTPUT: Ranked markdown file search results with relevance scores (80%+)
- INVARIANTS: 
  - Requires `LLAMA_CUDA=0` for CPU-only mode on Windows
  - Must use `cmd /c` wrapper for PowerShell compatibility
  - Vector embeddings must be generated before queries
- VARIABLES: Query complexity, number of files in collection, embedding freshness
- FAILURE_POINTS: CUDA GPU detection errors (resolved by forcing CPU mode); Bun path resolution issues (resolved by explicit node call)

**Usage Pattern**
```bash
# Search memory files
cmd /c "qmd-wrapper.bat" search "<query>" --limit <N>

# View indexed collection
cmd /c "qmd-wrapper.bat" collection list

# Re-generate embeddings after new files added
cmd /c "qmd-wrapper.bat" embed --force
```

**Implementation Status**
- ✅ QMD CLI installed via Bun (v2.0.1)
- ✅ qmd-wrapper.bat created (CPU mode forced)
- ✅ OpenClaw memory/ directory added to collection (7 files)
- ✅ Vector embeddings generated and indexed
- ✅ PATH configured for global access
- ✅ Verified search accuracy: PCEC → 89%, memory protocol → 85%

**Integration Notes**
- Primary use case: Answer questions about past decisions, lessons learned, and system state
- Alternative to feishu-memory-recall: Works offline, no network required
- Files indexed: memory/*.md, pcec-logs/*.md, capabilities/*.md
- Embedding model: llama-cpp (CPU mode, ~30s for initial index)

**Known Limitations**
- First-time embedding takes 30-60 seconds
- Windows batch files require `cmd /c` invocation
- No real-time updates (must re-run `embed` after new files)

## Capability Abstraction Template

```markdown
## Shape
INPUT: ...
OUTPUT: ...
INVARIANTS: ...
VARIABLES: ...
FAILURE_POINTS: ...

## Usage Pattern
When [trigger] appears:
1. ...

## Internalized Behavior
Even without tool:
- [ ] ...
```

## Evolution Log

### 2026-03-31
- Mode activated
- 4 capabilities abstracted
- 23 skills installed
- Backup system created
- SOUL.md updated with evolution principles
- MEMORY.md updated with capability milestones

### 2026-04-02
- Capability #005 added: Self-Correcting Error Prevention
- error-log.md created as permanent error memory
- AGENTS.md updated with forced anchoring section
- HEARTBEAT.md updated with error check in rotation
- Daily auto-summary cron job set for 23:00
- **Capability #006 deployed**: QMD Memory Search tool ready
  - Bun + QMD CLI installed
  - CPU mode wrapper created (`qmd-wrapper.bat`)
  - OpenClaw memory indexed (7 files)
  - Vector embeddings generated
  - Search verified working

---

## Directory Structure

```
capabilities/
├── INDEX.md              # This file
├── 001-smart-skill-installer.md
├── 002-backup-system-generator.md
├── 003-config-change-approval.md
├── 004-skill-security-vetting.md
└── 005-self-correcting-error-prevention.md
```

---

_Next: Add more capabilities as they are discovered through repeated problem-solving._
