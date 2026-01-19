import requests
from strands import Agent
from strands.models import BedrockModel
from strands.tools import tool
import argparse
import os

parser = argparse.ArgumentParser(prog="Strands Git Agent CLI")
parser.add_argument("query", help="The query you want the agent to perform")
args = parser.parse_args()

token  = os.getenv("github_token")

# 1. Define the Bedrock Model
model = BedrockModel(
    model_id="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
    region_name="us-east-1"
)

# 2. Define a simple tool

@tool
def create_github_repo(name):
        
    url = "https://api.github.com/user/repos"
    

    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28"
    }
    
    pay_load = {
        "name": name,
        "description": "This is your first repository",
        "homepage": "https://github.com",
        "private":False,
        "has_issues":True,
        "has_projects":True,
        "has_wiki":True
        }

    response = requests.post(url=url, headers=headers, json=pay_load)

    if response.status_code == 201:
        return f"Repository {name} created successfully."
    else:
        return f"Failed to create repository. Status code: {response.status_code}, Response: {response.text}"
        
@tool       
def delete_github_repo(name):
    url = f"https://api.github.com/repos/mkrkondareddy/{name}"
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28"
    }
    response = requests.delete(url=url, headers=headers)
    
    if response.status_code == 204:
        return f"Repository {name} deleted successfully."
    else:
        return f"Failed to delete repository. Status code: {response.status_code}, Response: {response.text}"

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
        "Do not provide any additional information other than the confirmation message."
    )
)


# 4. Run the Agent
if __name__ == "__main__":
    query = args.query
    # The agent will: 1. Reason 2. Call the tool 3. Provide the final answer
    response = git_agent(query)
    print(f"Agent: {response}")
    
    
    
# to run: python Agentic-workflows/Agentic/git-agent.py "Create a GitHub repository named 'test-repo'"