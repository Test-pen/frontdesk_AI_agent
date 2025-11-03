### Windows

1. Open Powershell as Administrator and run the following command:
   ```ps1
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope LocalMachine
   ```

2. Create and activiate python virtual Environment:
   ```ps1
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. Start the Knowledge Base API along with LiveKit Agent:
   ```ps1
   Set-ExecutionPolicy Bypass -Scope Process
   .\start_windows.ps1
   ```
