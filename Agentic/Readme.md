# Strands Git Agent CLI

A small CLI that uses a **Strands** agent and an **Amazon Bedrock** model to create or delete GitHub repositories from natural language commands.

---

## What it does

- Uses a Bedrock `BedrockModel` as the **reasoning** engine.
- Exposes two tools to the agent:
  - `create_github_repo(name)` – creates a repo for the authenticated user.
  - `delete_github_repo(name)` – deletes a repo under a given owner.
- Accepts a single text **query** on the command line and:
  1. Interprets the request.
  2. Calls the appropriate tool.
  3. Prints a confirmation or error.

---

## Security note

The sample code uses a hard-coded **GitHub Personal Access Token**.  
Replace it and never commit real tokens.

Example:

```python
import os
token = os.environ["GITHUB_TOKEN"]
Use a token with minimal required scopes (for example, repo).

Requirements
Python 3.9+

Python packages:

requests

strands

AWS credentials with access to the configured Bedrock model.

GitHub Personal Access Token.

Install dependencies:

bash
pip install requests strands
Configuration
Bedrock model
python
model = BedrockModel(
    model_id="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
    region_name="us-east-1"
)
Ensure:

The model_id exists in your account/region.

AWS credentials are configured (e.g. AWS CLI, env vars).

GitHub token
In the script, replace the sample token with your own handling:

python
token = "YOUR_GITHUB_TOKEN"  # or os.environ["GITHUB_TOKEN"]
Core tools (simplified)
python
@tool
def create_github_repo(name):
    url = "https://api.github.com/user/repos"
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    payload = {
        "name": name,
        "description": "This is your first repository",
        "homepage": "https://github.com",
        "private": False,
        "has_issues": True,
        "has_projects": True,
        "has_wiki": True,
    }
    response = requests.post(url=url, headers=headers, json=payload)

    if response.status_code == 201:
        return f"Repository {name} created successfully."
    return (
        f"Failed to create repository. "
        f"Status code: {response.status_code}, Response: {response.text}"
    )
python
@tool
def delete_github_repo(name):
    url = f"https://api.github.com/repos/mkrkondareddy/{name}"
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    response = requests.delete(url=url, headers=headers)

    if response.status_code == 204:
        return f"Repository {name} deleted successfully."
    return (
        f"Failed to delete repository. "
        f"Status code: {response.status_code}, Response: {response.text}"
    )
Change mkrkondareddy to your own GitHub username if needed.

Agent setup
python
git_agent = Agent(
    model=model,
    tools=[create_github_repo, delete_github_repo],
    system_prompt=(
        "You are a helpful GitHub Assistant. "
        "When a user asks about creating a GitHub repository, use the create_github_repo tool."
        "When a user asks about deleting a GitHub repository, use the delete_github_repo tool."
        "Provide a confirmation of the repository creation."
        "Provide a confirmation of the repository deletion."
        "Take the repository name as input from the user."
    ),
)
The agent chooses the correct tool based on the query and returns a natural language answer.

Usage
The script uses argparse to read a single query argument:

bash
python Agentic-workflows/Agentic/git-agent.py "Create a GitHub repository named 'test-repo'"
More examples:

Create a repo:

bash
python git-agent.py "Create a GitHub repository named 'my-sample-repo'"
Delete a repo:

bash
python git-agent.py "Delete the GitHub repository named 'my-sample-repo'"
The script:

Parses the query.

Calls git_agent(query).

Prints the agent’s response.