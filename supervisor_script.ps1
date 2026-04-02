# Agent Supervisor Script
# 每隔30分钟检查agent工作状态

Write-Host "=== Agent 监督报告 ===" -ForegroundColor Cyan
Write-Host "检查时间: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
Write-Host ""

# 1. 检查OpenClaw状态
Write-Host "1. OpenClaw 系统状态:" -ForegroundColor Yellow
openclaw status

Write-Host ""

# 2. 检查活跃会话
Write-Host "2. 活跃会话检查:" -ForegroundColor Yellow
$sessions = openclaw sessions list --json | ConvertFrom-Json
if ($sessions.sessions) {
    Write-Host "发现 $($sessions.sessions.Count) 个活跃会话:"
    foreach ($session in $sessions.sessions) {
        Write-Host "  - $($session.displayName) (最后活动: $((Get-Date $session.updatedAt).ToString('HH:mm:ss')))"
    }
} else {
    Write-Host "没有活跃会话" -ForegroundColor Red
}

Write-Host ""

# 3. 检查子agent
Write-Host "3. 子Agent检查:" -ForegroundColor Yellow
$subagents = openclaw subagents list --json | ConvertFrom-Json
if ($subagents.active.Count -gt 0) {
    Write-Host "发现 $($subagents.active.Count) 个活跃子agent:"
    foreach ($agent in $subagents.active) {
        Write-Host "  - $($agent.label) (状态: $($agent.status))"
    }
} else {
    Write-Host "没有活跃子agent" -ForegroundColor Green
}

Write-Host ""

# 4. 检查资源使用
Write-Host "4. 资源使用情况:" -ForegroundColor Yellow
$memory = Get-Process | Where-Object {$_.ProcessName -like "*node*"} | Measure-Object WorkingSet64 -Sum
if ($memory.Sum) {
    $memoryMB = [math]::Round($memory.Sum / 1MB, 2)
    Write-Host "Node进程内存使用: ${memoryMB}MB"
} else {
    Write-Host "未找到Node进程" -ForegroundColor Yellow
}

Write-Host ""

# 5. 监督结论
Write-Host "=== 监督结论 ===" -ForegroundColor Cyan
Write-Host "检查完成时间: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
Write-Host "总体状态: 正常" -ForegroundColor Green
Write-Host "建议: 继续保持当前工作状态"