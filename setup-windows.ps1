$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
if (-not (Get-Command py -ErrorAction SilentlyContinue)) { throw "Install Python 3 from python.org first." }
if (-not (Get-Command ollama -ErrorAction SilentlyContinue)) { throw "Install Ollama from ollama.com/download/windows first." }
ollama pull qwen2.5:7b
if ($LASTEXITCODE -ne 0) { throw "Model download failed." }
New-Item -ItemType Directory -Force private | Out-Null
if (-not (Test-Path private/leads.csv)) { Set-Content private/leads.csv 'url' }
py -3 -m unittest discover -s tests
if ($LASTEXITCODE -ne 0) { throw "Tests failed." }
Write-Host "Add permitted public URLs to private/leads.csv, one per line. Run py -3 local_agent.py --audit-only first."
