# Requires PowerShell 7+
# NOTE: For Activate.ps1 to work, your execution policy must allow script execution:
#       Run as admin: `Set-ExecutionPolicy RemoteSigned`

$ErrorActionPreference = "Stop"

# Activate virtual environment
& "venv\Scripts\Activate.ps1"

# Start uvicorn server in the background
$uvicorn = Start-Process -FilePath "python" -ArgumentList "-m", "uvicorn", "kb_main:app", "--reload" -PassThru

# Start livekit_agent.py in the background
$livekit = Start-Process -FilePath "python" -ArgumentList "livekit_agent.py", "dev" -PassThru

# Define cleanup function
function Cleanup {
    Write-Host "Cleaning up..."

    if ($uvicorn -and !$uvicorn.HasExited) {
        $uvicorn.Kill()
    }

    if ($livekit -and !$livekit.HasExited) {
        $livekit.Kill()
    }
}

# Register cleanup to run on exit
$null = Register-EngineEvent PowerShell.Exiting -Action { Cleanup }

# Wait for both processes to exit
$uvicorn.WaitForExit()
$livekit.WaitForExit()
# Requires PowerShell 7+

$ErrorActionPreference = "Stop"

# Activate virtual environment
& "venv\Scripts\Activate.ps1"

# Start uvicorn server in the background
$uvicorn = Start-Process -FilePath "python" -ArgumentList "-m", "uvicorn", "kb_main:app", "--reload" -PassThru

# Start livekit_agent.py in the background
$livekit = Start-Process -FilePath "python" -ArgumentList "livekit_agent.py", "dev" -PassThru

# Define cleanup function
function Cleanup {
    Write-Host "Cleaning up..."

    if ($uvicorn -and !$uvicorn.HasExited) {
        $uvicorn.Kill()
    }

    if ($livekit -and !$livekit.HasExited) {
        $livekit.Kill()
    }
}

# Register cleanup to run on exit
$null = Register-EngineEvent PowerShell.Exiting -Action { Cleanup }

# Wait for both processes to exit
$uvicorn.WaitForExit()
$livekit.WaitForExit()
