# Copyright (c) 2026 Phil Hunt

Stop-Process `
    -Id (Get-Content -Path "$PSScriptRoot\__pycache__\PID.txt" -Raw) `
    -Force
