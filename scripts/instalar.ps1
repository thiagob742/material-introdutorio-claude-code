# Instala agents e skills do kit em %USERPROFILE%\.claude (Windows PowerShell)
# Uso:  powershell -ExecutionPolicy Bypass -File scripts\instalar.ps1
$Kit = Split-Path -Parent $PSScriptRoot
$Destino = Join-Path $env:USERPROFILE ".claude"
New-Item -ItemType Directory -Force -Path (Join-Path $Destino "agents"), (Join-Path $Destino "skills") | Out-Null

Get-ChildItem (Join-Path $Kit "agents\*.md") | ForEach-Object {
  $alvo = Join-Path $Destino "agents\$($_.Name)"
  if (Test-Path $alvo) { Write-Host "  [mantido] agents\$($_.Name)" } else { Copy-Item $_.FullName $alvo; Write-Host "  [ok] agents\$($_.Name)" }
}
Get-ChildItem (Join-Path $Kit "skills") -Directory | ForEach-Object {
  $alvo = Join-Path $Destino "skills\$($_.Name)"
  if (Test-Path $alvo) { Write-Host "  [mantido] skills\$($_.Name)" } else { Copy-Item $_.FullName $alvo -Recurse; Write-Host "  [ok] skills\$($_.Name)" }
}
$mem = Join-Path $Destino "CLAUDE.md"
if (-not (Test-Path $mem)) { Copy-Item (Join-Path $Kit "templates\usuario-global\CLAUDE.md") $mem; Write-Host "  [ok] CLAUDE.md global criado (personalize!)" }
Write-Host "`nPronto. Abra o Claude Code e rode /agents para conferir."
