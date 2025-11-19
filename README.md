## OCI Agent ADK Demo

This repository contains a minimal Oracle Cloud Infrastructure (OCI) Agent Development Kit (ADK) example called **File Agent**. The agent exposes common file-system operations as ADK tools and can be registered against an existing OCI Generative AI Agent endpoint.

### What's Included
- `File Agent.py` – Implements the agent, tool definitions, and interactive CLI loop
- This README – Setup and usage instructions

### Prerequisites
- Python 3.8+
- OCI Python SDK with ADK extras: `pip install oci oci-addons-adk`
- Existing OCI config file (`~/.oci/config`) with the `GURU` profile or update the profile name in the script
- An OCI Generative AI Agent endpoint OCID to replace in the script

### Quick Start
```bash
python "File Agent.py"
```

The CLI will prompt for actions (type `quit` to exit). Before running, update:
- `profile` / `region` in the `AgentClient` definition if needed
- `agent_endpoint_id` with your deployed ADK endpoint OCID

### Tools Provided
- `list_files(path=".")` – Lists the files/directories at the given path
- `read_file(path)` – Reads and returns file contents
- `run_bash(command)` – Executes a shell command and returns stdout/stderr
- `edit_file(path, old_text, new_text)` – Replaces text in a file or creates a new file when `old_text` is empty

### Notes
- Keep API keys and OCI configs outside of source control
- The current instructions enforce concise, command-line-style responses from the agent
- Extend the script by adding new `@tool` functions and passing them into the `Agent` constructor

### Next Steps
1. Commit the two files in this folder
2. Create the GitHub repository named `OCI-Agent-ADK-Demo`
3. Push the commit with `git push -u origin main`

Feel free to enhance the README with architecture diagrams, screenshots, or additional tooling instructions as the project evolves.

