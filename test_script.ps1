$output = "SCRIPT_OUTPUT: " + (Get-Date).ToString()
$output | Out-File -FilePath "C:\Users\Administrator\.openclaw\workspace\test_output.txt" -Encoding UTF8
Write-Output $output
