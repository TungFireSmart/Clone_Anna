$envFile = Join-Path $PSScriptRoot '.env'
if (Test-Path $envFile) {
  Get-Content $envFile | ForEach-Object {
    if ($_ -match '^[^#].*=') {
      $parts = $_ -split '=',2
      [System.Environment]::SetEnvironmentVariable($parts[0], $parts[1])
    }
  }
}

& 'D:\Fsales_PCCC\.venv\Scripts\python.exe' -m uvicorn api_server:app --host 127.0.0.1 --port 18991
