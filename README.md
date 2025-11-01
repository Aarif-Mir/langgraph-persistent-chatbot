# LangGraph Chatbot

A conversational AI chatbot application built with LangGraph and Streamlit, featuring persistent conversation threading and automatic thread title generation.

##  Main Features

1. **1️⃣ Thread Handling with UUIDs** – Assigning unique IDs to manage multiple independent chat sessions. Each conversation thread gets a UUID-based identifier, enabling seamless switching between different conversations without interference.

2. **2️⃣ Streaming Chat Responses** – Enabling real-time, token-by-token AI responses for a dynamic user experience. Responses stream directly to the UI as they're generated, providing immediate feedback without waiting for complete responses.

3. **3️⃣ LangGraph Conversational Memory** – Preserving contextual continuity across user turns using graph-based state management. The LangGraph framework maintains conversation state and context, ensuring the AI remembers previous interactions within each thread.

4. **4️⃣ SQLite3 Integration** – Persisting conversation data (threads, titles, and messages) across sessions. All conversations are stored locally in SQLite, allowing you to resume chats even after restarting the application.

5. **5️⃣ State Persistence & Retrieval** – Syncing Streamlit's frontend session state with backend storage for reliable continuity. Frontend session state is automatically synchronized with LangGraph's checkpoint system, ensuring data consistency and reliability.

### Additional Features

- **Interactive Chat Interface**: Clean and intuitive Streamlit-based web interface for chatting with an AI assistant
- **Automatic Thread Titles**: AI-generated thread titles based on conversation content (max 5 words)
- **Conversation Management**: Easy access to all previous conversations via sidebar navigation

##  Technology Stack

- **Frontend**: Streamlit
- **Backend**: LangGraph (LangChain's graph-based workflow framework)
- **LLM**: Groq (llama-3.1-8b-instant model)
- **Database**: SQLite (for conversation persistence)
- **Framework**: LangChain

##  Prerequisites

- Python 3.8 or higher
- Groq API key ([Get one here](https://console.groq.com/))

##  Installation

1. **Clone the repository** (or navigate to the project directory):
   ```bash
   cd langgraph-persistent-chatbot
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv myvenv
   ```

3. **Activate the virtual environment**:
   - On Windows:
     ```bash
     myvenv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source myvenv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**:
   Create a `.env` file in the project root with your Groq API key:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

##  Usage

1. **Start the application**:
   ```bash
   streamlit run fronted.py
   ```

2. **Access the application**:
   - The application will automatically open in your default web browser

3. **Using the chatbot**:
   - Type your message in the chat input at the bottom
   - Click "New Chat" in the sidebar to start a new conversation thread
   - Select any previous conversation from the sidebar to resume it
   - Each conversation thread will automatically get a title based on your first message

##  Project Structure

```
ChatBot/
├── fronted.py                          # Streamlit frontend application
├── langgraph_database_backand.py       # LangGraph backend with SQLite persistence
├── requirements.txt                    # Python dependencies
├── chatbot.db                          # SQLite database (created automatically)
├── .env                                # Environment variables (create this)
└── README.md                           # This file
```

##  Code Overview

### Frontend (`fronted.py`)
- Handles the Streamlit UI and user interactions
- Manages conversation threads and message history
- Implements thread title generation using Groq LLM
- Provides sidebar navigation for conversation management

### Backend (`langgraph_database_backand.py`)
- Defines the LangGraph state graph for conversation flow
- Implements SQLite-based checkpointing for persistence
- Provides functions to retrieve all threads and thread metadata
- Uses Groq's llama-3.1-8b-instant model for chat responses

##  Key Components

### Chat State
```python
class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
```

### Graph Structure
- **START** → **chat_node** → **END**
- Single node graph that processes messages and generates responses

### Database Schema
The SQLite database (`chatbot.db`) stores:
- Conversation checkpoints with thread IDs
- Thread metadata including generated titles
- Message history for each thread

##  Dependencies

- `langgraph` - Graph-based workflow for LangChain
- `langchain` - Framework for building LLM applications
- `langchain_community` - Community integrations for LangChain
- `langchain_groq` - Groq integration for LangChain
- `langgraph-checkpoint-sqlite` - SQLite checkpointing for LangGraph
- `streamlit` - Web application framework
- `python-dotenv` - Environment variable management


##  Future Enhancements

Potential improvements:
- Support for multiple LLM providers (OpenAI, Anthropic, etc.)
- Export conversations to different formats
- Search functionality across conversation history
- Conversation deletion and management
- Custom model configuration
- Multi-user support with authentication



