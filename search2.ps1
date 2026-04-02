$files = Get-ChildItem "C:\Users\Administrator\.openclaw\agents\main\sessions\*.jsonl"
$pattern = "QMD|向量|embedding|本地模型"
$results = @()
foreach ($f in $files) {
    $content = Get-Content $f.FullName -Raw -Encoding UTF8
    if ($content -match $pattern) {
        $lines = $content -split "`n"
        for ($i = 0; $i -lt $lines.Length; $i++) {
            if ($lines[$i] -match $pattern) {
                $results += "$($f.Name) LINE$($i+1): $($lines[$i].Substring(0, [Math]::Min(300, $lines[$i].Length)))"
            }
        }
    }
}
$results | Select-Object -First 10
