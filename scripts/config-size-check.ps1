# 配置文件大小监控脚本 - 用于触发 OpenClaw 配置精简策略
# 目标：确保核心 YAML/JSON 配置文件 ≤10KB (10240 bytes)

param(
    [int]$MaxSizeKB = 10,
    [string[]]$TargetPaths = @("C:\Users\Administrator\.openclaw", "C:\Users\Administrator\.openclaw\workspace")
)

Write-Host "🔍 Checking config file sizes..." -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host "Max size: $MaxSizeKB KB per file`n" -ForegroundColor Yellow

$oversized = @()

foreach ($path in $TargetPaths) {
    if (-not (Test-Path $path)) {
        Write-Host "⚠️  Path not found: $path" -ForegroundColor Gray
        continue
    }
    
    Get-ChildItem -Path $path -Recurse -File -Include *.json,*.yaml,*.yml | ForEach-Object {
        $sizeKB = $_.Length / 1KB
        
        if ($sizeKB -gt $MaxSizeKB) {
            $oversized += [PSCustomObject]@{
                File = $_.FullName
                SizeKB = [math]::Round($sizeKB, 2)
                ExcessKB = [math]::Round($sizeKB - $MaxSizeKB, 2)
            }
            
            Write-Host "⚠️  OVERSIZED: $($_.Name)" -ForegroundColor Red
            Write-Host "   Path: $($_.FullName)" -ForegroundColor Gray
            Write-Host "   Size: $($_.Length/1KB) KB (exceeds by $($sizeKB - $MaxSizeKB) KB)`n" -ForegroundColor Yellow
        }
    }
}

if ($oversized.Count -eq 0) {
    Write-Host "✅ All files under $MaxSizeKB KB limit!" -ForegroundColor Green
} else {
    Write-Host "`n📊 Summary:" -ForegroundColor Yellow
    Write-Host "$oversized.Count files exceed the $MaxSizeKB KB limit" -ForegroundColor Yellow
    $oversized | Format-Table -AutoSize
}

exit 0
