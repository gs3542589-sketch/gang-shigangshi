param(
    [ValidateSet("commit","sync","push","status")]
    [string]$Mode = "status"
)

$ErrorActionPreference = "Stop"
$Workspace = "$env:USERPROFILE\.openclaw\workspace"
$LogDir = "$Workspace\memory\sessions"
$GitDir = "$Workspace\.git"

function Write-Log {
    param([string]$Msg, [string]$Level = "INFO")
    $ts = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Write-Host "[$ts] [$Level] $Msg"
}

function Get-RepoStatus {
    if (-not (Test-Path $GitDir)) {
        Write-Log "Not a Git repo, skipping" "WARN"
        return $false
    }
    Push-Location $Workspace
    try {
        $status = git status --porcelain
        if ($status) {
            Write-Log "Detected $($status.Count) changed file(s)"
            $status | Select-Object -First 10 | ForEach-Object { Write-Log "  $_" }
            return $true
        } else {
            Write-Log "No changes"
            return $false
        }
    } finally { Pop-Location }
}

function Invoke-AutoCommit {
    Push-Location $Workspace
    try {
        $msg = "auto-sync $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
        git add -A
        $output = git commit -m $msg 2>&1
        if ($LASTEXITCODE -eq 0) { Write-Log "Commit OK: $msg" }
        else { Write-Log "Commit failed: $output" "ERROR" }
        return $LASTEXITCODE -eq 0
    } finally { Pop-Location }
}

function Invoke-AutoPush {
    Push-Location $Workspace
    try {
        $remote = git remote -v 2>$null | Select-Object -First 1 | ForEach-Object { $_ -split '\s+' | Select-Object -Index 1 }
        if (-not $remote) {
            Write-Log "No remote configured, skip push" "WARN"
            return $false
        }
        $branch = git branch --show-current
        if (-not $branch) { $branch = "master" }
        $output = git push origin $branch 2>&1
        if ($LASTEXITCODE -eq 0) { Write-Log "Push OK" }
        else { Write-Log "Push failed: $output" "ERROR" }
        return $LASTEXITCODE -eq 0
    } finally { Pop-Location }
}

Write-Log "=== Auto Sync start (mode=$Mode) ==="

switch ($Mode) {
    "status"  { $null = Get-RepoStatus }
    "commit"  { if (Get-RepoStatus) { $null = Invoke-AutoCommit } }
    "sync"    { if (Get-RepoStatus) { $null = Invoke-AutoCommit; $null = Invoke-AutoPush } }
    "push"    { $null = Invoke-AutoPush }
}

Write-Log "=== Auto Sync done ==="
