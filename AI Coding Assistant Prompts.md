# AI Coding Assistant Prompts (Autonomous MCP-Enabled Edition)

Here are the full, comprehensive prompts you can copy and paste directly into an AI coding assistant (like Cursor, GitHub Copilot, ChatGPT, or Claude). They have been upgraded to ensure **full Model Context Protocol (MCP) connectivity**, allowing your local AI agents (such as Claude Desktop, Cursor, or autonomous Python workers) to fully operate, read, write, and trigger workflows across your BikoOS / marketing dashboard ecosystem without human intervention.

---

## Prompt 1: Fix UI, Add "Done" Status, Edit/Read Features & MCP Tool Hooks

*Use this prompt to fix the broken buttons, add task management features, and expose UI actions as MCP-callable tools so an AI agent can control the dashboard.*

**Role:** You are an expert Frontend Developer & MCP Integration Architect.

**Context:** I am working on a marketing dashboard web app (part of the BikoOS / SEO & Content Platform). I have a list of tasks/alerts (like "No campaigns are being tracked" or "Revisit ICP"). Currently, the "GO THERE ->" buttons do not work, there is no way to mark tasks as done, and there is no way to click into a task to read or edit it. Additionally, the UI must be controllable by AI agents via Model Context Protocol (MCP) servers.

**Task:** Write the code to implement the following features using `[Insert your framework here, e.g., React, Vue, or Vanilla JS]`:

1. **Fix the "GO THERE" Button & Expose Action Handlers:**
   * Add an `onClick` event handler to the "GO THERE" button.
   * Ensure it routes the user to the correct URL or opens the correct side-panel/modal for that specific task (`handleNavigate(taskId, targetUrl)`).
   * Expose these navigation and state actions via a clean global/API event bus or WebSocket bridge so external MCP tools can trigger them programmatically.
2. **Implement "Mark as Done" (Checkbox):**
   * When the user (or an AI agent via MCP) toggles the checkbox on the left of the task, update the task's state to `status: 'completed'`.
   * Change the UI visually so it's clearly completed (e.g., strikethrough text, greyed out).
3. **Add a Filter for "Active" vs "Done":**
   * Create a UI toggle or tab system at the top of the list (e.g., buttons for "Active Tasks" and "Completed Projects").
   * When "Completed Projects" is clicked, filter the list to only show items where `status === 'completed'`.
4. **Click to Read/Edit & AI Execution Trigger:**
   * Make the task title or task card clickable to open a Modal/side-drawer displaying full details (Title, Description, Category, Priority, Assigned MCP Tool).
   * Include editable form fields for Title and Description, plus "Save Changes", "Close", and "Mark as Active" buttons.
   * Add a **"Run with AI (MCP)"** button inside the modal that dispatches the task context to the connected MCP orchestrator for autonomous execution.

Please provide the state management logic, component structure, MCP event bridge hooks, and CSS classes matching a clean dark mode theme.

---

## Prompt 2: Local Software Polling System + Universal MCP Server Bridge

*Use this if you need a local backend and frontend that communicate locally while exposing all tasks and endpoints as an MCP Server so AI agents can fully drive the system.*

**Role:** You are a Senior Full-Stack Developer & MCP Systems Engineer.

**Task:** I need to build a local polling system and universal MCP server bridge for my web application. The frontend must automatically check for updates from a local backend every 5 seconds, and the backend must expose standard **Model Context Protocol (MCP)** endpoints/tools so any MCP-compatible AI client (Claude, Cursor, local agents) can read, create, update, and execute tasks autonomously. Everything must run locally with zero external cloud dependencies.

**Tech Stack:** Node.js (Express + `@modelcontextprotocol/sdk`), SQLite (or local JSON file), and Vanilla JavaScript (or React) for the frontend.

**Requirements:**

1. **The Backend & MCP Server (`server.js`):**
   * Run an Express server on `localhost:3000` alongside an MCP Server (supporting both `stdio` and `SSE` transports so multiple AI clients and local MCPs can connect simultaneously).
   * Maintain a local database (SQLite or JSON) storing tasks with fields: `id`, `title`, `description`, `status` (`'active'`, `'in_progress'`, `'completed'`), `mcp_target` (which MCP server handles this task), and `ai_logs`.
   * Expose REST endpoints (`GET /api/tasks`, `POST /api/tasks`, `PUT /api/tasks/:id`) **AND** mirror them as MCP Tools (`list_tasks`, `create_task`, `update_task_status`, `execute_task_via_mcp`) and MCP Resources (`task://list`, `task://{id}`).
2. **The Frontend (Polling & Live AI Sync Logic):**
   * Use `setInterval` to `fetch('http://localhost:3000/api/tasks')` every 5000ms (5 seconds) so changes made by autonomous MCP AI agents appear live on the dashboard.
   * Include a lightweight loading spinner that only shows if a request takes longer than 500ms, plus an indicator badge when an AI agent is actively modifying a task.
   * Display a "Connection Lost" banner if the local server goes down while continuing background reconnection attempts.

Please write the complete code for `server.js` (including the MCP SDK setup) and the frontend `index.html`/`app.js`.

---

## Prompt 3: Local AI Polling/Survey Analysis Model (MCP-Connected)

*Use this to run a local AI model (Ollama) to analyze survey/polling data and publish results directly through MCP tools for downstream automation.*

**Role:** You are an AI Engineer specializing in local LLMs and Model Context Protocol (MCP) automation.

**Task:** Build a Python worker script that uses a local Large Language Model (Ollama) to analyze polling/survey data and connects with local MCP servers so the AI can autonomously store insights, update Second Brain / Content Hub records, and trigger follow-up tasks without human intervention. No external cloud APIs are allowed.

**Requirements:**

1. Read a local CSV file containing survey responses (`Respondent_ID`, `Question`, `Response`).
2. Connect to a locally running Ollama instance (`http://localhost:11434`) using the `ollama` Python library.
3. Connect to local MCP servers using the Python `mcp` client SDK (`ClientSession` over `stdio` or `SSE`) so the script can discover and invoke any connected MCP tools (e.g., filesystem, SQLite, local dashboard task server, or Second Brain MCP).
4. Iterate through the CSV responses and prompt the local LLM to analyze sentiment (`Positive`, `Negative`, `Neutral`), extract the main topic, and decide whether an automated follow-up task should be created via MCP.
5. Save the combined results (`Original Response`, `Sentiment`, `Topic`, `MCP_Action_Taken`) into a local JSON/CSV file **and** automatically push actionable items to the local dashboard via the connected MCP tool.
6. Include setup instructions for Ollama (`llama3` or `mistral`) and the Python `mcp` SDK.

---

## Prompt 4: Master Autonomous MCP Orchestrator (Full AI-Driven Execution)

*Use this prompt to wire all your local MCP servers together so an AI agent can autonomously run your entire workspace pipeline end-to-end with strict ownership/scope guardrails.*

**Role:** You are an Autonomous AI Systems Architect specializing in Multi-MCP Orchestration.

**Task:** Build an MCP Orchestrator & Universal Host configuration that connects to **all configured local MCP servers** (e.g., Filesystem, Git, SQLite/Database, Browser/Playwright, BikoOS Dashboard API, and Local LLM/Ollama) so that an AI agent can run tasks end-to-end autonomously.

**Requirements:**

1. **Universal MCP Registry (`mcp_config.json` & Dynamic Loader):**
   * Create a unified configuration and Python/Node loader that automatically connects to all defined `stdio` and `SSE` MCP servers, aggregates their available Tools, Resources, and Prompts into a single unified toolset, and resolves naming collisions by prefixing tools (e.g., `dashboard__create_task`, `git__status`, `fs__read_file`).
2. **Autonomous Execution Loop (ReAct / Tool-Use Agent):**
   * Implement an autonomous agent loop powered by a local LLM (Ollama with tool-calling support) or Claude MCP client that takes a high-level goal or dashboard task, inspects available MCP tools, plans multi-step actions, executes them sequentially, verifies outcomes, and marks the task `'completed'` upon success.
3. **Workspace Governance & Safety Guardrails:**
   * Enforce strict directory allowlists and read-only vs. write-approved boundaries (e.g., isolating unverified/staging repositories, never exposing credentials or `.env` files, and requiring explicit approval flags before external deployments or destructive git operations).
   * Log every MCP tool call, input payload, and output result to an auditable local `mcp_execution.log` file.

Provide the complete orchestrator code, sample `mcp_config.json`, and instructions to run it in fully autonomous mode.

---

## How to Use These Prompts

* **If you are using ChatGPT or Claude:** Paste the prompt directly into the chat. If using Claude Desktop, ensure your `claude_desktop_config.json` is wired to the MCP servers generated in Prompts 2 & 4.
* **If you are using Cursor or GitHub Copilot:** Highlight the specific file you want to change, open the chat (`Ctrl+L` / `Cmd+L`), paste the prompt, and hit enter. Replace `[Insert your framework here...]` with your actual stack (e.g., React, Vue, Python, or plain HTML/JS).