$files = Get-ChildItem "C:\Users\Administrator\.openclaw\agents\main\sessions\*.jsonl"
$pattern = "QMD|embedding|本地向量|节省|token"
foreach ($f in $files) {
    $matches = Select-String -Path $f.FullName -Pattern $pattern -Encoding utf8 -List
    foreach ($m in $matches) {
        $line = $m.Line.Substring(0, [Math]::Min(250, $m.Line.Length))
        Write-Host "$($f.Name) LINE$($m.LineNumber): $line"
    }
}
