# MARTIN AI — Personal AI Assistant

<p align="center">
  <strong>A Personal AI That Remembers, Understands and Acts.</strong>
</p>

<p align="center">
  Built with Python · Qwen3 8B · Ollama · MySQL
</p>

---

## Overview

**Martin** is a personal AI desktop assistant designed to make everyday computer interactions smarter and more efficient.

Powered by a locally running Large Language Model (LLM), Martin can understand natural-language instructions, remember useful information about its user, search the web, read documents and launch desktop applications.

Unlike a basic chatbot, Martin combines conversational AI with persistent memory and practical computer automation.

## Features

### 1. Intelligent AI Conversations
- Natural-language conversations powered by Qwen3 8B.
- Context-aware responses using conversation history.
- Locally hosted AI inference through Ollama.

### 2. Persistent Memory System
- Remembers useful information about the user.
- Stores personal preferences, educational details, goals and relationship context.
- Uses MySQL for long-term memory storage.
- Retrieves relevant memories when answering questions.
- Retains saved information across application restarts.

### 3. Desktop Application Launcher
- Launches installed desktop applications through natural-language commands.
- Supports commands such as "Open Brave" or "Launch Calculator".
- Uses application discovery to identify installed applications.

### 4. Web Search
- Retrieves current information from the internet.
- Integrates Tavily for web search.
- Provides search results as additional context for AI responses.

### 5. Document Understanding
- Reads supported document formats.
- Extracts document content for AI analysis.
- Answers questions about provided files.

Supported formats include:
- TXT
- PDF
- DOCX
- PY
- JSON
- CSV
- Markdown
- LOG

### 6. Desktop Command Center
- Custom desktop interface.
- Integrated AI chat.
- Dashboard and system monitoring.
- Settings and appearance customization.
- Application initialization and service status.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Qwen3 8B | Language model |
| Ollama | Local LLM execution |
| MySQL | Persistent memory storage |
| CustomTkinter | Desktop interface |
| Tavily | Web search |
| PyPDF | PDF processing |
| python-docx | DOCX processing |
| Git & GitHub | Version control |

## Architecture

Martin follows a modular architecture that separates AI reasoning, memory management, database operations and external tools.

```text
                  MARTIN AI
                      |
             Desktop Interface
                      |
                 Brain Core
                      |
             Intent / Tool Router
                      |
          +-----------+-----------+
          |           |           |
       AI Model     Memory       Tools
          |           |           |
       Ollama       Memory      Web Search
       Qwen3 8B     Engine      File Reader
                       |        App Launcher
                    MySQL
```

### Project Structure

```text
Martin/
│
├── config/
│   ├── __init__.py
│   └── settings.py
│
├── src/
│   ├── brain/
│   │   ├── brain.py
│   │   ├── context.py
│   │   ├── conversation.py
│   │   ├── extractor.py
│   │   ├── intent_router.py
│   │   ├── ollama_client.py
│   │   ├── prompts.py
│   │   └── tool_router.py
│   │
│   ├── database/
│   │   ├── connection.py
│   │   └── manager.py
│   │
│   ├── memory/
│   │   ├── engine.py
│   │   ├── manager.py
│   │   ├── long_term.py
│   │   └── short_term.py
│   │
│   ├── tools/
│   │   ├── app_discovery.py
│   │   ├── app_launcher.py
│   │   ├── file_reader.py
│   │   └── web_search.py
│   │
│   ├── core/
│   ├── ui/
│   ├── vision/
│   └── voice/
│
├── assets/
├── data/
├── docs/
├── logs/
├── tests/
│
├── launcher.py
├── main.py
├── setup.py
├── requirements.txt
├── start_martin.bat
├── .env.example
├── .gitignore
└── README.md
```

## Installation

### Prerequisites

Before installing Martin, make sure you have:

- Python installed.
- MySQL Server installed and running.
- Ollama installed.
- Git installed.

### 1. Clone the Repository

```bash
git clone https://github.com/AnubhavRai04/Martin-Ai-.git
```

```bash
cd Martin-Ai-
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the AI Model

Install and start Ollama, then run:

```bash
ollama pull qwen3:8b
```

Make sure the Ollama service is running before starting Martin.

### 5. Configure Environment Variables

Create a `.env` file in the project root.

Use the following template:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=YOUR_DATABASE_PASSWORD
DB_NAME=jarvis_db

TAVILY_API_KEY=YOUR_TAVILY_API_KEY
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

Replace the placeholders with your own credentials. Never upload your actual `.env` file to GitHub.

### 6. Configure MySQL

Create the database:

```sql
CREATE DATABASE jarvis_db;
```

Martin's database components handle its memory operations.

### 7. Launch Martin

For the desktop interface:

```bash
python launcher.py
```

Alternatively, use:

```bash
python main.py
```

Or launch through the Windows batch file:

```bash
start_martin.bat
```

## Example Commands

Try interacting with Martin using natural-language instructions:

| Command | Action |
|---|---|
| "Hello Martin" | Start a conversation |
| "Remember that I am learning Java" | Save a personal memory |
| "What programming language am I learning?" | Retrieve a saved memory |
| "Open Brave for me" | Launch Brave browser |
| "Search the latest AI news" | Search the web |
| "Read my document.pdf" | Read a supported document |

## Project Goals

Martin is being developed with the following long-term goals:

- More advanced contextual memory.
- Improved natural-language task execution.
- Voice-based interaction.
- Enhanced computer automation.
- Better personalization.
- Expanded AI capabilities.

These are development goals, not all currently implemented features.

## Security

- API keys and database credentials should be stored in environment variables.
- Never commit `.env` files.
- Do not publish database backups or private user data.
- Review dependencies and permissions before running the application.

## Developer

**Anubhav Rai**

Student Developer | BCA — Data Science and Analytics

GitHub: [@AnubhavRai04](https://github.com/AnubhavRai04)

## Project Status

**Active Development**

Martin is an independently developed AI assistant project. Features and architecture are continuously being improved.

---

<p align="center">
  <strong>MARTIN AI</strong><br>
  A Personal AI That Remembers, Understands and Acts.
</p>
