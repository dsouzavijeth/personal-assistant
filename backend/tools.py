from datetime import datetime
from langchain_core.tools import tool

calendar = []  # list[dict]
inbox = [
    {
        "id": 1,
        "from": "sarah@example.com",
        "subject": "Project update",
        "body": "Can you send me the latest project status?",
        "received_at": datetime.now().isoformat(),
    },
    {
        "id": 2,
        "from": "john@example.com",
        "subject": "Meeting follow-up",
        "body": "Thanks for the meeting today.",
        "received_at": datetime.now().isoformat(),
    },
]
sent = []  # list[dict]


@tool
def create_calendar_event(title: str, date: str, time: str, duration_minutes: int = 60) -> str:
    """Create a calendar event."""
    event = {
        "id": len(calendar) + 1,
        "title": title,
        "date": date,
        "time": time,
        "duration_minutes": duration_minutes,
    }
    calendar.append(event)
    return f"✅ Event created: '{title}' on {date} at {time} for {duration_minutes} minutes."


@tool
def list_calendar_events() -> str:
    """List all calendar events."""
    if not calendar:
        return "No events scheduled."
    return "\n".join(
        [
            f"- [ID: {e['id']}] {e['title']} on {e['date']} at {e['time']} ({e['duration_minutes']} min)"
            for e in calendar
        ]
    )


@tool
def cancel_calendar_event(event_id: int) -> str:
    """Cancel a calendar event by ID."""
    event = next((e for e in calendar if e["id"] == event_id), None)
    if not event:
        return f"❌ No event found with ID {event_id}."

    calendar.remove(event)
    return f"✅ Event '{event['title']}' cancelled."


@tool
def send_email(to: str, subject: str, body: str) -> str:
    """Send an email."""
    email = {
        "id": len(sent) + 1,
        "to": to,
        "subject": subject,
        "body": body,
        "sent_at": datetime.now().isoformat(),
    }
    sent.append(email)
    return f"✅ Email sent to {to} (Subject: {subject})."


@tool
def list_emails() -> str:
    """List emails in inbox."""
    if not inbox:
        return "Inbox is empty."
    return "\n".join(
        [f"- [ID: {e['id']}] From: {e['from']} | {e['subject']}" for e in inbox]
    )


@tool
def draft_email(to: str, subject: str, body: str) -> str:
    """Draft an email."""
    return f"✅ Draft saved.\nTo: {to}\nSubject: {subject}\n\n{body}"
