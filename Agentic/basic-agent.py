from strands import Agent
from strands.models import BedrockModel
from strands.tools import tool

# 1. Define the Bedrock Model

model = BedrockModel(
    model_id="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
    region_name="us-east-1"
)

# 2. Define a simple tool
@tool
def get_weather(city: str) -> str:
    """Retrieves the current weather for a specific city."""
    # In a real app, you'd call a weather API here.
    return f"The weather in {city} is currently sunny and 75°F."

# 3. Initialize the Agent

weather_agent = Agent(
    model=model,
    tools=[get_weather],
    system_prompt=(
        "You are a helpful Weather Assistant. "
        "When a user asks about the weather, use the get_weather tool. "
        "Provide a friendly summary and suggest if they need an umbrella or a coat."
    )
)


# 4. Run the Agent
if __name__ == "__main__":
    query = "What is the weather like in New York right now?"
    print(f"User: {query}\n")
    
    # The agent will: 1. Reason 2. Call the tool 3. Provide the final answer
    response = weather_agent(query)
    print(f"Agent: {response}")

# # 4. Run the Agent
# response = weather_agent("What is the weather like in Seattle and should I bring a jacket?")
# print(response)