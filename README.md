# 🤖 Agentic AI Assistant

Welcome to the **Agentic AI Assistant** project! This is a modern, lightweight web application built to demonstrate the power of local Agentic AI. Instead of just answering questions, this AI is given **agency** to think, decide, and call specific external tools (like a weather fetcher) to solve problems!

---

## ✨ Features

- **🧠 Agentic Decision Making**: Uses `LangChain` and local LLMs (`Qwen 2.5`) to dynamically decide when to use tools.
- **🛠️ Custom Tools Integration**: Easily extensible with Python functions using the `@tool` decorator.
- **🎨 Premium Web UI**: A beautiful, dark-themed, glassmorphic chat interface.
- **💬 Conversation Memory**: The AI remembers previous context within the chat session.
- **🔒 Local & Private**: Runs entirely locally via Ollama, ensuring data privacy.

---

## 🏗️ Architecture

- **Backend**: `Flask` (Python)
- **AI Framework**: `LangChain` (`langchain-core`, `langchain-ollama`)
- **Frontend**: Vanilla HTML, CSS (Glassmorphism), and JavaScript
- **Model**: `qwen2.5:7b` (via `Ollama`)

---

## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Prerequisites

1. **Python 3.8+** installed.
2. **Ollama** installed on your system.
3. Pull the `qwen2.5:7b` model in Ollama:
   ```bash
   ollama run qwen2.5:7b
   ```

### Installation

1. Clone or download this repository.
2. Install the required Python packages:
   ```bash
   pip install flask langchain-core langchain-ollama
   ```

### Running the App

1. Start the Flask server:
   ```bash
   python app.py
   ```
2. Open your web browser and navigate to:
   **[http://127.0.0.1:5055](http://127.0.0.1:5055)**

---

## 🛠️ How it Works (`agent.py`)

The core of the intelligence lives in `agent.py`.
When you send a message, the following happens:
1. The message is passed to `ChatOllama` along with a list of available tools.
2. The model decides if it needs a tool to answer the query (e.g., asking for the weather in Tokyo).
3. If it does, a **Tool Call** is triggered, and the background Python function (`get_weather`) runs.
4. The result is fed back to the model.
5. The model formulates the final conversational response based on the tool's result and sends it to the UI!

---

## 📸 Screenshots

*(You can add the screenshots or GIFs of your project in action here!)*

---

*Built with ❤️ to explore the future of autonomous local AI agents.*
