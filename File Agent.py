from typing import Dict
from oci.addons.adk import Agent, AgentClient, tool
import os
import json
import subprocess

# Convert your existing tools to use @tool decorator
@tool
def list_files(path: str = ".") -> str:
    """List files and directories at a given path"""
    files = os.listdir(path)
    return json.dumps(files, indent=2)

@tool
def read_file(path: str) -> str:
    """Read the contents of a file"""
    with open(path, 'r') as f:
        return f.read()

@tool
def run_bash(command: str) -> str:
    """Run a bash command and return the output"""
    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True
    )
    return f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"

@tool
def edit_file(path: str, old_text: str, new_text: str) -> str:
    """Edit a file by replacing old text with new text"""
    if old_text == "":
        with open(path, 'w') as f:
            f.write(new_text)
        return "File created"
    
    with open(path, 'r') as f:
        content = f.read()
    
    new_content = content.replace(old_text, new_text)
    
    with open(path, 'w') as f:
        f.write(new_content)
    
    return "File edited"

def main():
    # Create an agent client with your authentication
    client = AgentClient(
        auth_type="api_key",  # or "security_token" for testing
        profile="GURU",
        region="us-ashburn-1",  # replace with your region
    )

    # Create the agent with your tools and instructions
    agent = Agent(
        client=client,
        agent_endpoint_id="ocid1.genaiagentendpoint.oc1.iad.amaaaaaa5kvp65iaewjlvu5ktren7nwgnnkx242yupi63tseaba2tmztd6ra",  # from Step 1
        instructions="""You are a helpful file management assistant. 
Examples of tool chaining:
- To count lines in Python files: First use list_files() to see files, then use run_bash('wc -l *.py') to count lines
- To read specific files: First use list_files() to see what's available, then use read_file() on specific files
- To edit files: First use read_file() to see current content, then use edit_file() to make changes

Always break complex tasks into simple steps using multiple tools.

RULES:
- Show results directly without explanations
- Use simple, direct language
- Format output like command-line tools
- No verbose descriptions unless specifically asked

Be concise and Linux-like in your responses.""",
        tools=[list_files, read_file, run_bash, edit_file]
    )

    # Sync your local tools to the remote agent
    agent.setup()

    # Interactive CLI
    while True:
        try:
            prompt = input("\n💬 What would you like me to do? (or 'quit' to exit)\n> ")
            if prompt.lower() == 'quit':
                break
            
            # Run the agent with your prompt
            response = agent.run(prompt)
            response.pretty_print()
            
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break

if __name__ == "__main__":
    main()