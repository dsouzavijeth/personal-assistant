# 🤖 Personal Assistant — LangGraph Subagents + CopilotKit

A multi-agent personal assistant that handles **calendar management** and **email management** through a supervisor-based delegation architecture. Built with LangGraph, CopilotKit, Next.js, and FastAPI.

---

## ✨ Features

- **Supervisor agent** that intelligently routes requests to the right subagent
- **Calendar subagent** — schedule, list, and cancel events
- **Email subagent** — send, draft, and list emails
- **Streaming chat UI** powered by CopilotKit
- **Multi-agent subagent architecture** with no human-in-the-loop interruptions
- **FastAPI backend** serving the LangGraph agent graph
- **Next.js frontend** with a Copilot sidebar chat interface

---

## Architecture

```
User Message
     │
     ▼
┌─────────────────┐
│ Supervisor Agent│
└────────┬────────┘
         │
    ┌────┴────┐
    ▼         ▼
┌────────┐ ┌────────┐
│Calendar│ │ Email  │
│Subagent│ │Subagent│
└────────┘ └────────┘
```

### Agents

| Agent | Responsibility |
|---|---|
| **Supervisor** | Classifies the request and delegates to the correct subagent |
| **Calendar Subagent** | Handles scheduling, listing, and cancelling events |
| **Email Subagent** | Handles sending, drafting, and listing emails |

### Request Flow

1. User sends a message from the frontend chat UI
2. The **Supervisor agent** receives and classifies the request
3. Supervisor delegates to `handle_calendar` or `handle_email`
4. The selected subagent executes the appropriate tool
5. The final response streams back to the UI

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | Next.js, React, CopilotKit UI |
| **Backend** | FastAPI, LangGraph, LangChain, langchain-openai |
| **Model** | `openai/gpt-oss-20b` via Nebius |
| **Package Manager** | uv |

---

## 📁 Project Structure

```
.
├── backend/
│   ├── agent.py          # LangGraph supervisor + subagent definitions
│   ├── server.py         # FastAPI server entry point
│   └── tools.py          # Calendar and email tool implementations
│
├── frontend/
│   ├── app/
│   │   ├── api/
│   │   │   └── copilotkit/
│   │   │       └── route.ts
│   │   ├── globals.css
│   │   ├── layout.tsx
│   │   └── page.tsx
│   ├── package.json
│   └── tsconfig.json
│
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Node.js 18+
- Python 3.11+
- [uv](https://github.com/astral-sh/uv) installed
- A valid **Nebius API key**

---

### Frontend Setup

**1. Create the Next.js app (first time only):**
```bash
npx create-next-app@latest . --typescript --app --no-src-dir --no-tailwind
```

**2. Install dependencies:**
```bash
npm install
npm install @copilotkit/react-core @copilotkit/react-ui @copilotkit/runtime @ag-ui/client
```

**3. Start the dev server:**
```bash
npm run dev
```

Frontend runs at → `http://localhost:3000`

---

### Backend Setup

**1. Add backend dependencies:**
```bash
uv add fastapi uvicorn python-dotenv langgraph langchain langchain-openai
```

**2. Create a `.env` file in the project root:**
```env
NEBIUS_API_KEY=your_api_key_here
```

**3. Sync dependencies:**
```bash
uv sync
```

**4. Start the backend server:**
```bash
uv run python server.py
```

Backend runs at → `http://localhost:8000`

---

## 🧰 Available Tools

### Calendar Tools

| Tool | Description |
|---|---|
| `create_calendar_event` | Schedule a new calendar event |
| `list_calendar_events` | List all upcoming events |
| `cancel_calendar_event` | Cancel an event by ID |

### Email Tools

| Tool | Description |
|---|---|
| `send_email` | Send an email to a recipient |
| `draft_email` | Create a draft email |
| `list_emails` | List emails in the inbox |

### Supervisor Tools

| Tool | Description |
|---|---|
| `handle_calendar` | Route request to the Calendar subagent |
| `handle_email` | Route request to the Email subagent |

---

## 💬 Example Prompts

**Calendar**
```
Schedule a meeting with John on Monday at 3pm
List my upcoming events
Cancel event 1
```

**Email**
```
Send an email to sarah@example.com about the project update
Draft an email to john@example.com thanking him for the meeting
List my emails
```

**Combined**
```
Schedule a meeting with Sarah tomorrow at 2pm and send her a reminder email
```

---

## 📋 Quick Reference

```bash
# Frontend
npx create-next-app@latest . --typescript --app --no-src-dir --no-tailwind
npm install
npm install @copilotkit/react-core @copilotkit/react-ui @copilotkit/runtime @ag-ui/client
npm run dev

# Backend
uv add fastapi uvicorn python-dotenv langgraph langchain langchain-openai
uv sync
uv run python server.py
```