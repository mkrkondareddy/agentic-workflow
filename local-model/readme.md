# Ollama Chat API Python Example

A simple Python script that queries a local Ollama instance via its Chat API to generate responses using the `smollm2` model.

## Features

- Sends chat messages to Ollama's `/api/chat` endpoint
- Uses non-streaming mode for simple JSON response
- Pretty-prints the AI-generated response

## Prerequisites

### 1. Install Ollama
- **Minimum requirements:** 16GB RAM, 12GB+ storage, 4+ CPU cores 
- Download from [ollama.com](https://ollama.com/download)
- **Linux/macOS:** `curl -fsSL https://ollama.com/install.sh | sh` 
- **Windows:** Download and run the installer 

### 2. Pull and Run a Model from command line
```bash
# Pull the smollm2 model (or any model you prefer)
ollama pull smollm2
```

# Start Ollama server (runs on http://localhost:11434)
``` bash
ollama run <model-name>

example: ollama run smollm2
```

3. Install Python Dependencies
```bash
pip install requests
```

#### Usage
Ensure Ollama is running with the smollm2 model loaded

Run the script:

```bash
python ollama_chat.py
```

#### Script Breakdown
python
### Connects to Ollama's Chat API at <http://localhost:11434/api/chat>
### Sends a JSON payload with model name and user message
### Extracts and prints the AI response content
API Reference
This uses Ollama's /api/chat endpoint:

POST http://localhost:11434/api/chat

Payload format: {"model": "smollm2", "stream": false, "messages": [{"role": "user", "content": "..."}]}

Customization
Change model to any installed Ollama model (ollama list)

Modify messages array for multi-turn conversations

Set "stream": true for real-time streaming responses

### Troubleshooting
Connection refused: Ensure ollama serve is running

Model not found: Run ollama pull smollm2

Out of memory: Use smaller models or increase system resources


##############################################################################################

# Ollama Chat CLI

A simple command-line tool that queries local Ollama models using the official Python client.

## Features

- Single command to chat with any Ollama model
- Uses official `ollama-python` client with Pydantic response handling
- Pretty-prints AI responses
- Command-line argument for easy scripting

## Prerequisites

### 1. Install Ollama
- **Minimum:** 16GB RAM, 12GB+ storage [web:64]
- Download: [ollama.com/download](https://ollama.com/download)
- **Linux/macOS:** `curl -fsSL https://ollama.com/install.sh | sh`
- **Windows:** Download installer [web:66]

### 2. Pull a Model
```bash
ollama pull smollm2  # or llama3.2, phi3, etc.
ollama run smollm2      # Start server (localhost:11434)
```

### 3. Install Python Dependencies
``` bash
pip install ollama
```

### Installation
``` bash
# Clone/download this repo
git clone <repo>
cd ollama-chat-cli
```

# Make executable (Linux/macOS)
``` bash
chmod 700 ollama_chat.py
```

## Usage
```bash
# Basic usage
python ollama_chat.py "Write a poem about DevOps"

# Or as CLI tool (Linux/macOS)
./ollama_chat.py "Explain Kubernetes scheduling"
```

### Customization
Change model: Edit model = "smollm2" to any installed model (ollama list)

Multi-turn chat: Modify messages array to include previous assistant/user exchanges

Full response: Replace pprint(response["message"]["content"]) with pprint(response) to see complete response object

### Troubleshooting
| Issue               | Solution                             |
| ------------------- | ------------------------------------ |
| ImportError: ollama | pip install ollama                   |
| Connection refused  | ollama serve must be running         |
| Model not found     | ollama pull <model>                  |
| File name conflict  | Don't name script ollama.py          |

### API Reference
Uses Ollama's /api/chat endpoint via Python client:

==> ollama.chat(model, messages) → ChatResponse object

