$ErrorActionPreference = "Stop"
$SK = Split-Path -Parent $MyInvocation.MyCommand.Path
if (-not (Get-Command uv -ErrorAction SilentlyContinue)) { Write-Host "Installing uv..."; irm https://astral.sh/uv/install.ps1 | iex }
if (-not (Test-Path "$SK\.venv\Scripts\python.exe")) { uv venv "$SK\.venv" --python 3.12 }
uv pip install --python "$SK\.venv\Scripts\python.exe" pycairo numpy pillow scipy pythaitts==1.0.0 edge-tts
if ($LASTEXITCODE) { throw "Could not install skill dependencies" }
& "$SK\.venv\Scripts\python.exe" -c "import cairo, numpy, PIL, scipy, pythaitts, edge_tts; print('python deps OK')"
$ff = (ffmpeg -hide_banner -version 2>$null | Select-Object -First 3) -join " "
if ($ff -notmatch "libass") { Write-Warning "ffmpeg with libass + librubberband is required (e.g. winget install Gyan.FFmpeg)" } else { Write-Host "ffmpeg OK" }
