# Strands Git Agent CLI

A small CLI that uses a **Strands** agent and an **Amazon Bedrock** model to create or delete GitHub repositories from natural language commands.

---

## What it does

- Uses a Bedrock `BedrockModel` as the **reasoning** engine.
- Exposes two tools:
  - `create_github_repo(name)` – create a repo.
  - `delete_github_repo(name)` – delete a repo.
- Takes a single text query, chooses the right tool, and prints a confirmation or error.

---

## Prerequisites

- Python 3.9+
- Packages: `requests`, `strands`
- GitHub Personal Access Token with repo permissions
- AWS credentials configured (for example `aws configure` or environment variables) with access to the Bedrock model

Install Python deps:

```bash
pip install requests strands

```


---

Configuration:
AWS / Bedrock

``` bash
model = BedrockModel(
    model_id="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
    region_name="us-east-1",
)
```

Make sure the model exists in your account/region and AWS credentials are set up.

GitHub token
Use an environment variable instead of a hard-coded token:

```bash
import os
token = os.environ["GITHUB_TOKEN"]
```
Create a token with the minimal repo scope.

---

Core tools (simplified):
```bash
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

```
Replace mkrkondareddy with your GitHub username.

---
### Agent setup

```bash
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
```
---

### Usage
Run with a natural language query:
``` bash
python Agentic-workflows/Agentic/git-agent.py "Create a GitHub repository named 'test-repo'"
```

More examples:
``` bash
# Create a repo
python git-agent.py "Create a GitHub repository named 'my-sample-repo'"

# Delete a repo
python git-agent.py "Delete the GitHub repository named 'my-sample-repo'"

```
