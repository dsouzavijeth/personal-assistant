import os
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver
from dotenv import load_dotenv

from tools import (
    create_calendar_event, list_calendar_events, cancel_calendar_event,
    send_email, list_emails, draft_email,
)

load_dotenv()

def make_model():
    return ChatOpenAI(
        model="openai/gpt-oss-20b",
        temperature=0,
        api_key=os.environ.get("NEBIUS_API_KEY"),
        base_url="https://api.tokenfactory.nebius.com/v1/",
    )

# ── Subagents ─────────────────────────────────────────────────────

calendar_agent = create_agent(
    make_model(),
    tools=[create_calendar_event, list_calendar_events, cancel_calendar_event],
    system_prompt=(
        "You are a calendar management assistant. "
        "Help the user create, view, and cancel calendar events. "
        "Execute calendar actions directly when the request is clear. "
        "Do not ask for confirmation unless a required field is genuinely missing."
    ),
)

email_agent = create_agent(
    make_model(),
    tools=[send_email, list_emails, draft_email],
    system_prompt=(
        "You are an email management assistant. "
        "Help the user draft, send, and read emails. "
        "Execute email actions directly when the request is clear. "
        "Do not ask for confirmation unless a required field is genuinely missing."
    ),
)

# ── Subagents wrapped as supervisor tools ─────────────────────────

@tool
def handle_calendar(request: str) -> str:
    """Delegate a calendar-related task to the calendar subagent."""
    result = calendar_agent.invoke({"messages": [{"role": "user", "content": request}]})
    messages = result.get("messages", [])
    for msg in reversed(messages):
        if hasattr(msg, "content") and msg.content:
            return msg.content
    return "Calendar agent completed with no response."


@tool
def handle_email(request: str) -> str:
    """Delegate an email-related task to the email subagent."""
    result = email_agent.invoke({"messages": [{"role": "user", "content": request}]})
    messages = result.get("messages", [])
    for msg in reversed(messages):
        if hasattr(msg, "content") and msg.content:
            return msg.content
    return "Email agent completed with no response."


# ── Supervisor ────────────────────────────────────────────────────

checkpointer = MemorySaver()

graph = create_agent(
    make_model(),
    tools=[handle_calendar, handle_email],
    system_prompt=(
        "You are a personal assistant that coordinates calendar and email tasks. "
        "For anything related to scheduling, meetings, or events use handle_calendar. "
        "For anything related to emails, drafts, or inbox use handle_email. "
        "You may chain both for complex requests like scheduling a meeting and sending a reminder email. "
        "Delegate immediately when the request is clear. "
        "Do not ask for confirmation unless required information is missing. "
        "IMPORTANT: Once all requested tasks are completed, stop immediately and summarize what was done. "
        "Do NOT call any more tools after all tasks are finished."
    ),
    checkpointer=checkpointer,
)
