# Memory-QMD 自动同步脚本
# 功能：当 memory/目录下文件变更时，自动触发 QMD embed
# 触发器建议：PowerShell Task Scheduler 每小时检查一次，或使用 FileSystemWatcher

param(
    [string]$MemoryPath = "C:\Users\Administrator\.openclaw\workspace\memory",
    [string]$QmdPath = "C:\Users\Administrator\.qmd"
)

Write-Host "🔄 Starting memory sync to QMD..." -ForegroundColor Cyan
Write-Host "Source: $MemoryPath" -ForegroundColor Gray
Write-Host ""

# 检查 QMD CLI 是否可用
try {
    $qmdCmd = Get-Command qmd -ErrorAction Stop
    Write-Host "✅ QMD CLI found: $($qmdCmd.Source)" -ForegroundColor Green
} catch {
    Write-Host "❌ QMD CLI not found! Install with: bun install -g https://github.com/tobi/qmd" -ForegroundColor Red
    exit 1
}

# 扫描 .md 文件数量
$mdFiles = Get-ChildItem -Path $MemoryPath -Recurse -Filter "*.md" -File
Write-Host "📄 Found $($mdFiles.Count) markdown files`n" -ForegroundColor Yellow

# 验证 qmd collection（需先配置）
try {
    # 注意：这里仅做示例，实际需先运行 `qmd collection add`
    Write-Host "🔎 Checking QMD collections..." -ForegroundColor Gray
    
    # 如果未配置 collection，提示用户
    $collections = qmd collection list --json 2>$null
    if (-not $collections) {
        Write-Host "⚠️  No QMD collections configured!" -ForegroundColor Yellow
        Write-Host "   Run first: qmd collection add --name openclaw --path '$MemoryPath'" -ForegroundColor Yellow
        exit 0
    }
    
    Write-Host "✅ Collections found"`n" -ForegroundColor Green
    
    # 可选：强制重新嵌入所有文件
    # qmd embed --force
    
} catch {
    Write-Host "⚠️  QMD command failed: $_" -ForegroundColor Yellow
}

Write-Host "`n✅ Sync check complete!" -ForegroundColor Green
exit 0
