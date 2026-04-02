$ErrorActionPreference = "Stop"
$ScriptPath = "C:\Users\Administrator\.openclaw\workspace\scripts\auto-sync.ps1"

$Action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$ScriptPath`" -Mode commit"
$Trigger = New-ScheduledTaskTrigger -Once -At "2026-04-02T12:00:00"
$Trigger.RepetitionInterval = [TimeSpan]::FromMinutes(30)
$Trigger.RepetitionDuration = [TimeSpan]::FromDays(1)
$Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -RunOnlyIfNetworkAvailable:$false

Register-ScheduledTask -TaskName "OpenClawAutoSync" -Action $Action -Trigger $Trigger -Settings $Settings -Description "龙虾工作记忆自动同步，每30分钟检查并提交变更" -Force

Write-Host "[OK] 计划任务创建成功"
Get-ScheduledTask -TaskName "OpenClawAutoSync" | Select-Object TaskName, State
