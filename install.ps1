$ErrorActionPreference = "Stop"

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
  Write-Host "Installing Python 3.12 via winget..."
  winget install -e --id Python.Python.3.12
}

python -m pip install --upgrade pip
pip install -e .
if (-not (Test-Path "allow.yaml")) { Copy-Item "allow.yaml.example" "allow.yaml" }
if (-not (Test-Path "out-of-scope.yaml")) { Copy-Item "out-of-scope.yaml.example" "out-of-scope.yaml" }
New-Item -ItemType Directory -Force -Path "findings" | Out-Null
Write-Host "[+] N0wMI 0SINT installed! Try: n0wmi info"
