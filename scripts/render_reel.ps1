<#
.SYNOPSIS
  One-command QA -> Check -> Snapshot -> 1080x1920 30fps Render pipeline for Editorial Gallery Reels.

.EXAMPLE
  .\scripts\render_reel.ps1 -ProjectDir .\template -OutputFile .\renders\episode_v1.mp4 -SnapshotTimes "2,7,12,17"
#>
param(
  [string]$ProjectDir = ".\template",
  [string]$OutputFile = ".\renders\episode_v1.mp4",
  [string]$SnapshotTimes = "2,7,13,18",
  [int]$Workers = 4,
  [int]$Crf = 18,
  [string]$HyperFramesCli = "hyperframes"
)

$ErrorActionPreference = "Stop"
$projAbs = (Resolve-Path $ProjectDir).Path
$outDir = Split-Path -Parent $OutputFile
if ($outDir -and -not (Test-Path $outDir)) {
  New-Item -ItemType Directory -Force -Path $outDir | Out-Null
}
$outAbs = if ([System.IO.Path]::IsPathRooted($OutputFile)) { $OutputFile } else { Join-Path (Get-Location).Path $OutputFile }

Write-Host "=== 1/4 Pre-render QA Audit ===" -ForegroundColor Cyan
python (Join-Path $PSScriptRoot "qa_audit.py") --project $projAbs
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Push-Location $projAbs
try {
  Write-Host "=== 2/4 HyperFrames Check ===" -ForegroundColor Cyan
  & $HyperFramesCli check .
  if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

  Write-Host "=== 3/4 Verification Snapshots ===" -ForegroundColor Cyan
  & $HyperFramesCli snapshot . -o qa_snaps --at $SnapshotTimes
  if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

  Write-Host "=== 4/4 Final 1080x1920 30fps Render ===" -ForegroundColor Cyan
  & $HyperFramesCli render . -o $outAbs --workers $Workers --crf $Crf
  if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
finally {
  Pop-Location
}

Write-Host "`nDone! Output rendered to: $outAbs" -ForegroundColor Green
