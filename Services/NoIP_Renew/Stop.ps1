# Copyright (c) 2026 Phil Hunt

Stop-Process `
    -Id (Get-Content -Path "$PSScriptRoot\__pycache__\PID.txt" -Raw) `
    -Force

$IMAGE = "simaofsilva/noip-renewer:latest"

# Find all running container IDs spawned from this image
$containers = docker.exe ps -q --filter "ancestor=$IMAGE"

docker.exe stop $containers

