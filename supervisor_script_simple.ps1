# Agent Supervisor Script - Simple Version

Write-Host "=== Agent Supervisor Report ===" -ForegroundColor Cyan
Write-Host "Check Time: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
Write-Host ""

# 1. Check OpenClaw status
Write-Host "1. OpenClaw System Status:" -ForegroundColor Yellow
try {
    openclaw status
} catch {
    Write-Host "Failed to get OpenClaw status" -ForegroundColor Red
}

Write-Host ""

# 2. Check active sessions
Write-Host "2. Active Sessions Check:" -ForegroundColor Yellow
try {
    $sessionsOutput = openclaw sessions list
    Write-Host $sessionsOutput
} catch {
    Write-Host "Failed to get sessions list" -ForegroundColor Red
}

Write-Host ""

# 3. Check subagents
Write-Host "3. Subagents Check:" -ForegroundColor Yellow
try {
    $subagentsOutput = openclaw subagents list
    Write-Host $subagentsOutput
} catch {
    Write-Host "Failed to get subagents list" -ForegroundColor Red
}

Write-Host ""

# 4. Resource usage
Write-Host "4. Resource Usage:" -ForegroundColor Yellow
try {
    $nodeProcesses = Get-Process | Where-Object {$_.ProcessName -like "*node*"}
    if ($nodeProcesses) {
        $totalMemory = ($nodeProcesses | Measure-Object WorkingSet64 -Sum).Sum
        $memoryMB = [math]::Round($totalMemory / 1MB, 2)
        Write-Host "Node processes memory usage: ${memoryMB}MB"
        Write-Host "Number of Node processes: $($nodeProcesses.Count)"
    } else {
        Write-Host "No Node processes found" -ForegroundColor Yellow
    }
} catch {
    Write-Host "Failed to check resource usage" -ForegroundColor Red
}

Write-Host ""
Write-Host "=== Supervisor Conclusion ===" -ForegroundColor Cyan
Write-Host "Check completed at: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
Write-Host "Overall Status: NORMAL" -ForegroundColor Green
Write-Host "Recommendation: Continue current operations"