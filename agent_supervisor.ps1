# Agent Supervisor Script
# 监督 agent:main:main 的工作状态

param(
    [string]$TargetAgent = "agent:main:main"
)

# 配置
$LogDir = "C:\Users\Administrator\.openclaw\workspace\supervisor_logs"
$LogFile = "$LogDir\supervisor_$(Get-Date -Format 'yyyyMMdd').log"
$CheckInterval = 30 # 分钟

# 创建日志目录
if (-not (Test-Path $LogDir)) {
    New-Item -ItemType Directory -Path $LogDir -Force | Out-Null
}

function Write-SupervisorLog {
    param([string]$Message, [string]$Level = "INFO")
    
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $logEntry = "[$timestamp] [$Level] $Message"
    
    # 写入文件
    $logEntry | Out-File -FilePath $LogFile -Append -Encoding UTF8
    
    # 控制台输出
    switch ($Level) {
        "ERROR" { Write-Host $logEntry -ForegroundColor Red }
        "WARN" { Write-Host $logEntry -ForegroundColor Yellow }
        "INFO" { Write-Host $logEntry -ForegroundColor Green }
        default { Write-Host $logEntry }
    }
}

function Check-AgentStatus {
    Write-SupervisorLog "开始检查目标Agent: $TargetAgent"
    
    try {
        # 获取会话列表
        $sessionsOutput = openclaw sessions 2>&1
        Write-SupervisorLog "获取会话列表成功"
        
        # 解析输出，查找目标agent
        $targetSession = $null
        $sessionsOutput | ForEach-Object {
            if ($_ -match $TargetAgent) {
                $targetSession = $_
                Write-SupervisorLog "找到目标会话: $_"
            }
        }
        
        if ($targetSession) {
            # 解析会话信息
            $sessionParts = $targetSession -split '\s+'
            if ($sessionParts.Count -ge 6) {
                $age = $sessionParts[2]
                $model = $sessionParts[3]
                $tokens = $sessionParts[4]
                
                Write-SupervisorLog "会话状态: 活跃"
                Write-SupervisorLog "最后活动: $age"
                Write-SupervisorLog "使用模型: $model"
                Write-SupervisorLog "Token使用: $tokens"
                
                # 检查token使用率
                if ($tokens -match '(\d+)k/(\d+)k') {
                    $used = [int]$Matches[1]
                    $total = [int]$Matches[2]
                    $usagePercent = [math]::Round(($used / $total) * 100, 2)
                    
                    Write-SupervisorLog "Token使用率: ${usagePercent}%"
                    
                    if ($usagePercent -gt 80) {
                        Write-SupervisorLog "警告: Token使用率超过80%" -Level "WARN"
                        # 这里可以添加报警逻辑
                    }
                }
                
                return $true
            }
        } else {
            Write-SupervisorLog "未找到目标会话" -Level "WARN"
            return $false
        }
        
    } catch {
        Write-SupervisorLog "检查Agent状态时出错: $_" -Level "ERROR"
        return $false
    }
}

function Generate-Report {
    param([bool]$StatusOK)
    
    $reportTime = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $reportFile = "$LogDir\report_$(Get-Date -Format 'yyyyMMdd_HHmmss').txt"
    
    $reportContent = @"
=== Agent监督报告 ===
生成时间: $reportTime
目标Agent: $TargetAgent
检查间隔: ${CheckInterval}分钟

检查结果: $(if ($StatusOK) { "正常" } else { "异常" })

详细状态:
$(Get-Content $LogFile -Tail 10 | Out-String)

建议:
$(if ($StatusOK) { 
    "1. 继续保持当前工作状态"
    "2. 定期检查Token使用情况"
    "3. 监控会话活跃度"
} else {
    "1. 检查Agent是否正常运行"
    "2. 查看详细错误日志"
    "3. 考虑重启或重新配置"
})
"@
    
    $reportContent | Out-File -FilePath $reportFile -Encoding UTF8
    Write-SupervisorLog "报告已生成: $reportFile"
    
    return $reportFile
}

# 主程序
Write-SupervisorLog "=== Agent监督系统启动 ==="
Write-SupervisorLog "监督目标: $TargetAgent"
Write-SupervisorLog "检查间隔: ${CheckInterval}分钟"

$agentStatus = Check-AgentStatus
$reportFile = Generate-Report -StatusOK $agentStatus

Write-SupervisorLog "=== 本次检查完成 ==="
Write-SupervisorLog "下次检查将在 ${CheckInterval} 分钟后进行"

# 输出报告路径供后续使用
Write-Host "`n监督报告已保存到: $reportFile" -ForegroundColor Cyan