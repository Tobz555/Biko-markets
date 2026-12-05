# BikoOS / Marketing Dashboard: Complete Autonomous MCP-Connected System & Master Prompts

This single comprehensive document contains:
1. **The Master All-in-One System Prompt** (copy-paste this into Cursor, Claude, or Windsurf to build the entire full-stack, MCP-connected, AI-driven application in one go).
2. **Modular Prompts (1–4)** if you prefer building component-by-component (Frontend UI, Backend + MCP Server, Local Ollama Worker, and Multi-MCP Orchestrator).
3. **Unified MCP Configuration (`mcp_config.json`) & Governance Rules** aligned with your workspace boundaries.

---

## PART 1: THE MASTER ALL-IN-ONE PROMPT (Build the Entire Autonomous System)

*Copy and paste this single prompt into your AI coding assistant to generate the complete end-to-end application: Dark-Mode Dashboard UI, Local Polling Backend, Universal MCP Server, Local Ollama AI Worker, and Multi-MCP Autonomous Orchestrator.*

```text
Role: You are a Principal Full-Stack Engineer and Autonomous AI / Model Context Protocol (MCP) Architect.

Objective: Build a complete, local-first, autonomous marketing & operations dashboard system ("BikoOS Autonomous Task & MCP Hub") that can be operated both by a human in the browser and **100% autonomously by AI agents via Model Context Protocol (MCP)**—with zero external cloud API dependencies.

### System Architecture & Core Requirements

#### 1. Frontend Dashboard (`public/index.html` & `public/app.js` or React Single-File App)
- **Theme:** Clean, modern Dark Mode UI matching an executive marketing/operations dashboard.
- **Task Management & Broken Button Fixes:**
  - Render actionable task/alert cards (e.g., "No campaigns are being tracked", "Revisit ICP", "Run SEO Audit").
  - **Working "GO THERE ->" Button:** Wire `onClick` to `handleNavigate(taskId, targetUrl)` to route cleanly or open the contextual view/modal.
  - **Checkbox ("Mark as Done"):** Toggling the left checkbox updates `status: 'completed'`, applying strikethrough and muted opacity styling immediately.
  - **Active vs. Completed Tabs:** Top filter toggle between **"Active Tasks"** (`status !== 'completed'`) and **"Completed Projects"** (`status === 'completed'`).
  - **Click-to-Read/Edit Modal:** Clicking a task card opens a modal showing full details (`Title`, `Description`, `Category`, `Priority`, `Assigned MCP Target`, and `AI Execution Logs`). Include editable inputs for Title and Description, plus **"Save Changes"**, **"Close"**, **"Mark as Active"** (to undo completion), and **"Run with AI (MCP)"** (to trigger autonomous execution).
- **Non-Blocking 5-Second Local Polling & Live AI Sync:**
  - Poll `GET http://localhost:3000/api/tasks` every `5000ms` via `setInterval`.
  - Show a subtle loading spinner *only* if a fetch takes longer than `500ms`.
  - Diff incoming state against current state so DOM updates happen seamlessly without flickering or interrupting user typing in modals.
  - Display a pulsing **"AI Agent Active"** badge on tasks currently being modified or executed by an MCP client (`status === 'in_progress'`).
  - Display a non-intrusive **"Connection Lost — Reconnecting..."** banner if the backend goes offline, automatically recovering once back online.

#### 2. Local Backend + Universal MCP Server (`server.js`)
- **Tech Stack:** Node.js, Express, `@modelcontextprotocol/sdk`, and a local SQLite (or atomic JSON) database (`tasks.json` / `bikoos.db`).
- **Dual Transport MCP Server:** Expose MCP capabilities over both `stdio` (for Claude Desktop / Cursor / local orchestrators) and `SSE` (`/mcp/sse` + `/mcp/messages` on port `3000`) so multiple AI agents and MCP servers can connect simultaneously.
- **REST API + Mirrored MCP Tools & Resources:**
  - `GET /api/tasks` & MCP Tool `list_tasks` / Resource `task://list`: Return all tasks (filterable by status).
  - `POST /api/tasks` & MCP Tool `create_task`: Create a new task with `id`, `title`, `description`, `category`, `priority`, `status`, `targetUrl`, `mcp_target`, and `ai_logs`.
  - `PUT /api/tasks/:id` & MCP Tool `update_task`: Update task fields, status (`active`, `in_progress`, `completed`), or append to `ai_logs`.
  - `POST /api/tasks/:id/execute` & MCP Tool `dispatch_to_mcp`: Mark task `in_progress` and route execution to the autonomous MCP orchestrator.

#### 3. Multi-MCP Orchestrator & Universal Host (`orchestrator.py` or `orchestrator.js`)
- **Dynamic Multi-MCP Connection (`mcp_config.json`):**
  - Read `mcp_config.json` and connect simultaneously to **all configured local MCP servers** (e.g., BikoOS Dashboard MCP, Filesystem MCP, Git MCP, SQLite/Memory MCP, Playwright/Browser MCP, and Local Ollama AI Worker MCP).
  - Aggregate all discovered tools into a unified namespace (`<server_name>__<tool_name>`) so the AI agent has full visibility and control over the entire local environment.
- **Autonomous ReAct Execution Loop:**
  - Watch for tasks marked `in_progress` (or triggered via CLI/API).
  - Pass the task context and all aggregated MCP tools to a local tool-calling LLM via **Ollama** (`http://localhost:11434`, e.g., `llama3.1` or `mistral-nemo`) or an attached MCP sampling host.
  - Iteratively invoke MCP tools, capture outputs, append step-by-step reasoning to `ai_logs` via `dashboard__update_task`, and automatically mark the task `'completed'` upon verification.
- **Strict Workspace Governance & Provenance Guardrails:**
  - Enforce an explicit path allowlist (e.g., `/workspace/bikoos_candidate`) and block access to unverified repositories (such as `/workspace/monetization_bot_vercel`), `.env` secrets, credentials, and raw client databases unless explicitly approved.
  - Write a complete audit trail of every MCP tool invocation to `mcp_execution.log`.

#### 4. Local AI Survey / Polling Analysis Worker (`ai_survey_worker.py`)
- Connect to local Ollama (`http://localhost:11434`) and the local MCP server via the Python `mcp` SDK.
- Read local CSV survey/campaign feedback (`Respondent_ID`, `Question`, `Response`), classify sentiment (`Positive`, `Negative`, `Neutral`), extract key topics, save structured results to `survey_analysis_output.json`, and automatically invoke `dashboard__create_task` via MCP whenever negative sentiment or actionable campaign gaps are detected.

### Deliverables Required
Provide clean, complete, runnable code with exact setup instructions for:
1. `package.json` & `server.js` (Express + SQLite/JSON + Dual-Transport MCP Server)
2. `public/index.html` & `public/app.js` (Complete Dark-Mode Dashboard with 5s Polling, Modals, Filters, and MCP Triggers)
3. `mcp_config.json` & `orchestrator.py` (Multi-MCP Host + Autonomous Ollama ReAct Agent + Audit Logger)
4. `ai_survey_worker.py` (Local Ollama CSV Analyzer + MCP Task Creator)
5. Step-by-step terminal commands to install dependencies, pull Ollama models, wire into Claude Desktop / Cursor, and launch the full autonomous loop.
```

---

## PART 2: MODULAR PROMPTS (Use Individually If Needed)

### Prompt 1: Frontend UI, Task Management & MCP Event Hooks
> **Role:** Expert Frontend Developer & MCP Integration Architect.  
> **Task:** Using `[React / Vue / Vanilla JS]`, build a dark-mode marketing dashboard task list that fixes broken `"GO THERE ->"` buttons (`handleNavigate(taskId, targetUrl)`), adds a left checkbox to mark tasks `status: 'completed'` (with strikethrough/greyed-out styling), provides `"Active Tasks"` vs. `"Completed Projects"` filter tabs, and opens an edit/read Modal on card click (with Title, Description, Category, Priority, `"Save Changes"`, `"Close"`, `"Mark as Active"`, and a `"Run with AI (MCP)"` trigger button). Expose state actions on a clean client event bridge so MCP tools can control the UI live.

### Prompt 2: Local 5-Second Polling Backend + Universal MCP Server
> **Role:** Senior Full-Stack Developer & MCP Systems Engineer.  
> **Task:** Build a local Node.js (`Express` + `@modelcontextprotocol/sdk`) server on `localhost:3000` backed by SQLite or JSON (`id`, `title`, `description`, `status`, `mcp_target`, `ai_logs`). Expose REST endpoints (`GET /api/tasks`, `POST /api/tasks`, `PUT /api/tasks/:id`) and mirror every operation as MCP Tools (`list_tasks`, `create_task`, `update_task`, `dispatch_to_mcp`) and MCP Resources (`task://list`) over both `stdio` and `SSE`. Pair it with a frontend `setInterval` poller (every `5000ms`) featuring a `>500ms` delayed spinner, seamless state diffing, and a `"Connection Lost"` auto-reconnecting banner.

### Prompt 3: Local AI Survey/Polling Worker (Ollama + MCP Client)
> **Role:** AI Engineer specializing in Local LLMs & MCP Automation.  
> **Task:** Write a Python script using `ollama` (`http://localhost:11434`) and the Python `mcp` client SDK (`ClientSession`). Read a local CSV (`Respondent_ID`, `Question`, `Response`), analyze sentiment (`Positive`, `Negative`, `Neutral`) and extract topics locally without external APIs, save combined results to JSON/CSV, and automatically call the connected dashboard's `create_task` MCP tool whenever actionable issues are found. Include Ollama (`llama3.1` / `mistral`) installation steps.

### Prompt 4: Master Multi-MCP Autonomous Orchestrator
> **Role:** Autonomous AI Systems Architect.  
> **Task:** Build a Python/Node MCP Host (`orchestrator.py`) configured via `mcp_config.json` that connects to **all local MCP servers** (Dashboard, Filesystem, Git, SQLite, Browser/Playwright, Ollama Worker), namespaces their tools (`server__tool`), and runs a local LLM ReAct loop to execute dashboard tasks autonomously from start to finish. Enforce strict directory allowlists (excluding unverified repos and `.env` credentials) and log every MCP tool call to `mcp_execution.log`.

---

## PART 3: UNIFIED `mcp_config.json` & WORKSPACE GOVERNANCE TEMPLATE

Drop this configuration into your project root (or merge into `claude_desktop_config.json` / `.cursor/mcp.json`) so any AI host immediately gains access to every MCP server in your stack:

```json
{
  "mcpServers": {
    "bikoos-dashboard": {
      "command": "node",
      "args": ["./server.js", "--mcp-stdio"],
      "env": {
        "PORT": "3000",
        "DB_PATH": "./data/tasks.json"
      }
    },
    "workspace-filesystem": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "/workspace/bikoos_candidate"
      ]
    },
    "workspace-git": {
      "command": "uvx",
      "args": [
        "mcp-server-git",
        "--repository",
        "/workspace/bikoos_candidate"
      ]
    },
    "local-sqlite-brain": {
      "command": "uvx",
      "args": [
        "mcp-server-sqlite",
        "--db-path",
        "./data/second_brain.db"
      ]
    },
    "browser-automation": {
      "command": "npx",
      "args": [
        "-y",
        "@playwright/mcp@latest"
      ]
    }
  },
  "governance": {
    "allowedPaths": [
      "/workspace/bikoos_candidate",
      "./data"
    ],
    "blockedPaths": [
      "/workspace/monetization_bot_vercel",
      "**/.env*",
      "**/secrets/**"
    ],
    "requireHumanApprovalFor": [
      "git_push",
      "external_deploy",
      "delete_database"
    ]
  }
}
```

### Quick-Start Usage Checklist
1. **Generate the Codebase:** Paste **Part 1 (The Master All-in-One Prompt)** into Cursor (`Cmd/Ctrl + L`) or Claude to scaffold all files.
2. **Start Local AI:** Run `ollama serve` and `ollama pull llama3.1` in your terminal.
3. **Launch Dashboard + MCP Server:** Run `npm install && node server.js` (serves UI at `http://localhost:3000` and SSE MCP at `http://localhost:3000/mcp/sse`).
4. **Engage Full Autonomous Mode:** Run `python orchestrator.py` (or connect Claude Desktop/Cursor via `mcp_config.json`)—any task created on the dashboard or via survey polling will now be picked up, executed across your connected MCPs, logged, and marked **Done** automatically.