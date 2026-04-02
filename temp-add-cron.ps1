$token = "37c5607b7a569f4062697012e894957fe8927b57b1813b3b"
$body = @{
    name = "每日自动总结 - 23:00"
    schedule = @{
        kind = "cron"
        expr = "0 23 * * *"
        tz = "Asia/Shanghai"
    }
    payload = @{
        kind = "agentTurn"
        message = "执行每日自动总结：
1. 读取今天 memory/sessions/ 下的所有 session 文件
2. 读取 memory/error-log.md 检查有没有新错误记录
3. 读取 HEARTBEAT.md 当前状态
4. 提炼今日：知识点 / 我的偏好变化 / 重要教训
5. 写入 memory/sessions/YYYY-MM-DD-summary.md（总结文件）
6. 如果有重大教训，更新 MEMORY.md 教训区
7. 如果有新增错误，更新 capabilities/005-self-correcting-error-prevention.md 的 Pattern Library
"
        timeoutSeconds = 0
    }
    sessionTarget = "isolated"
    enabled = $true
} | ConvertTo-Json -Depth 10

$params = @{
    Uri = "http://127.0.0.1:18789/api/cron"
    Method = "POST"
    Headers = @{
        Authorization = "Bearer $token"
        "Content-Type" = "application/json"
    }
    Body = $body
}

try {
    $resp = Invoke-RestMethod @params
    Write-Host "SUCCESS:"
    $resp | ConvertTo-Json -Depth 5
} catch {
    Write-Host "ERROR: $($_.Exception.Message)"
    Write-Host "Status: $($_.Exception.Response.StatusCode)"
}
