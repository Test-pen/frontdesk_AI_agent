## Technologies

1. [FastAPI](https://pypi.org/project/fastapi/): API Web framework.
2. [SQLite3](https://sqlite.org/index.html): Database used for storing user requests.
3. [Sentence_Transformers](https://pypi.org/project/sentence-transformers/): Used for calculating similarity between user question/query and questions present in knowledge_base.

## Getting Started

### Linux

1. Setup the project by running:

   ```bash
   bash setup_linux.sh
   ```

2. Run the Knowledge Base agent along with LiveKit-Agent, using:
   ```bash
   bash start_linux.sh
   ```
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