$ErrorActionPreference = "Stop"

Write-Host "[1/3] Activating virtual environment..."
if (Test-Path ".\.venv\Scripts\Activate.ps1") {
    . .\.venv\Scripts\Activate.ps1
} else {
    Write-Host "No .venv found. Creating one..."
    python -m venv .venv
    . .\.venv\Scripts\Activate.ps1
}

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    throw "Python executable not found in .venv"
}

$PyExe = ".\.venv\Scripts\python.exe"

Write-Host "[2/3] Installing build dependencies..."
& $PyExe -m pip install -r requirements.txt
& $PyExe -m pip install pyinstaller

# Fail early if pygame is missing in the build environment.
& $PyExe -c "import pygame; print('pygame:', pygame.version.ver)"

Write-Host "[3/3] Building Snake.exe..."
& $PyExe -m PyInstaller --noconfirm --clean snake.spec

Write-Host "Build complete. EXE path: .\dist\Snake.exe"
