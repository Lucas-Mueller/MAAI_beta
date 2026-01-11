# Gemini Context: CV Assessment System

## Project Overview
This project is an **AI-powered CV Assessment System** designed to evaluate job candidates using a **Multi-Agent System (MAS)**. It leverages the **OpenAI Agents SDK** and **Model Context Protocol (MCP)** to orchestrate specialized agents that analyze specific aspects of a candidate's profile against a job description.

**Key Features:**
*   **Multi-Agent Evaluation:** Specialized agents for "Skill Fit" and "Cultural Fit", coordinated by a "Main Agent" and synthesized by a "Summary Agent".
*   **PDF Processing:** Extraction of text from Job Descriptions and CVs (PDF format).
*   **Web Interface:** A FastAPI-based backend serving a simple HTML/CSS/JS frontend for uploading files and viewing results.
*   **Database:** SQLite database for storing jobs, CVs, and evaluation history.
*   **MCP Integration:** Uses MCP servers (e.g., Brave search, local filesystem) to give agents tools.

## Architecture

### 1. Backend (`app.py`, `backend/`)
*   **Framework:** FastAPI.
*   **Entry Point:** `app.py` defines the API endpoints (`/upload`, `/evaluate`, `/results`).
*   **Core Logic:**
    *   `backend/pdf_processor.py`: Handles PDF text extraction.
    *   `backend/database.py`: Manages SQLite interactions.
    *   `cv_agents/agent_system.py`: Contains the agent definitions, handoff logic, and execution flow.

### 2. Agents (`cv_agents/`)
The system uses the `openai-agents` SDK.
*   **Main Agent:** Orchestrator. Receives the request and delegates.
*   **Skill Fit Agent:** Analyzes technical skills and experience.
*   **Cultural Fit Agent:** Analyzes soft skills and cultural alignment.
*   **Summary Agent:** Synthesizes findings into a final report with scores.
*   **Flow:** Main -> Skill Fit -> Cultural Fit -> Summary -> Main.

### 3. Frontend (`frontend/`)
*   **Stack:** Plain HTML, CSS, JavaScript.
*   **Interaction:** Communicates with the FastAPI backend via REST endpoints.

## Development & Usage

### Prerequisites
*   Python 3.10+
*   OpenAI API Key
*   Brave API Key (for web search capabilities via MCP)

### Setup
1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
2.  **Environment Variables:**
    Create a `.env` file in the root:
    ```env
    OPENAI_API_KEY=your_key_here
    BRAVE_API_KEY=your_key_here
    ```

### Running the Application
Start the server using the provided runner script:
```bash
python run.py
```
*   The application will be available at `http://localhost:8000`.

### Testing
*   **Unit Tests:** Located in `cv_agents/test_agents.py` (and potentially others).
*   **Manual Testing:** Use the web interface to upload a Job Description PDF and a CV PDF to see the agents in action.

## Key Files & Directories
*   `app.py`: Main FastAPI application.
*   `cv_agents/agent_system.py`: **CRITICAL**. Defines the agent personalities, instructions, and handoff graph.
*   `cv_agents/agents_configs.py`: Storage for agent system prompts/instructions.
*   `mcp_servers/`: Custom or adapted MCP server implementations.
*   `knowledge_base/`: Documentation for the Agents SDK and MCP. **Refer to this if you are unsure about the framework specific syntax.**
*   `claude.md`: Contains user-specific design principles and notes (Context).

## Design Principles (from User)
*   **Simplicity:** Code should be concise and easy to understand.
*   **Modularity:** Keep components loosely coupled.
*   **Documentation:** Document everything; create tests for crucial components.
*   **Cloud-Ready:** Keep in mind future hosting on AWS.

## Notes for Gemini
*   **Framework:** This project uses a specific `openai-agents` SDK that might be newer than your training data. **Always refer to `knowledge_base/` for syntax and usage examples** if you need to modify agent logic.
*   **MCP:** The agents use the Model Context Protocol. Check `mcp_servers/` for available tools.
