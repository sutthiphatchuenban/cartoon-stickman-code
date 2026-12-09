$ErrorActionPreference = "Stop"
$SK = Split-Path -Parent $MyInvocation.MyCommand.Path
if (-not (Get-Command uv -ErrorAction SilentlyContinue)) { Write-Host "Installing uv..."; irm https://astral.sh/uv/install.ps1 | iex }
if (-not (Test-Path "$SK\.venv\Scripts\python.exe")) {
    uv venv "$SK\.venv" --python 3.12
    if ($LASTEXITCODE) { throw "Could not create the skill's Python environment" }
}
uv pip install --python "$SK\.venv\Scripts\python.exe" pycairo numpy pillow scipy pythaitts==1.0.0 edge-tts
if ($LASTEXITCODE) { throw "Could not install skill dependencies" }
& "$SK\.venv\Scripts\python.exe" -c "import cairo, numpy, PIL, scipy, pythaitts, edge_tts; print('python deps OK')"
if ($LASTEXITCODE) { throw "Installed Python dependencies could not be imported" }
Get-Command ffmpeg, ffprobe -ErrorAction Stop | Out-Null
$filters = (ffmpeg -hide_banner -filters) -join "`n"
if ($LASTEXITCODE -or $filters -notmatch '\s+ass\s+V->V' -or $filters -notmatch '\s+rubberband\s+A->A') {
    throw "FFmpeg needs libass and librubberband (e.g. winget install Gyan.FFmpeg)"
}
Write-Host "FFmpeg filters and ffprobe OK"
