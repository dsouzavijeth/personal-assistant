"use client";

import { CopilotSidebar } from "@copilotkit/react-ui";

export default function HomePage() {
  return (
    <CopilotSidebar
      defaultOpen={false}
      labels={{
        title: "🤖 Personal Assistant",
        initial:
          "Hi! I can manage your calendar and emails.\n\nTry:\n• Schedule a meeting with John on Monday at 3pm\n• Send a follow-up email to sarah@example.com\n• List my upcoming events\n• Draft an email about the project update",
      }}
      instructions={
        "You are a helpful personal assistant. " +
        "Use handle_calendar for all scheduling and event tasks. " +
        "Use handle_email for all email tasks. " +
        "Delegate immediately when the request is clear. " +
        "Do not ask for confirmation unless required information is missing."
      }
    >
      <main
        style={{
          minHeight: "100vh",
          padding: "48px",
          fontFamily: "Arial, sans-serif",
          background: "#f9fafb",
        }}
      >
        <h1 style={{ fontSize: "2rem", marginBottom: "8px" }}>
          🤖 Personal Assistant
        </h1>
        <p style={{ color: "#6b7280", marginBottom: "32px" }}>
          Powered by LangGraph multi-agent + CopilotKit. Click the chat button →
        </p>

        <div
          style={{
            display: "grid",
            gridTemplateColumns: "1fr 1fr",
            gap: "24px",
            maxWidth: "800px",
          }}
        >
          <FeatureCard
            icon="🗓️"
            title="Calendar"
            items={["Schedule meetings", "List upcoming events", "Cancel events"]}
          />
          <FeatureCard
            icon="📧"
            title="Email"
            items={["Draft emails", "Send emails", "View inbox"]}
          />
          <FeatureCard
            icon="⚡"
            title="Direct execution"
            items={[
              "No approval step",
              "Actions run immediately",
              "Only asks questions when details are missing",
            ]}
          />
          <FeatureCard
            icon="🧠"
            title="Multi-agent"
            items={["Supervisor coordinates", "Calendar subagent", "Email subagent"]}
          />
        </div>
      </main>
    </CopilotSidebar>
  );
}

function FeatureCard({
  icon,
  title,
  items,
}: {
  icon: string;
  title: string;
  items: string[];
}) {
  return (
    <div
      style={{
        background: "#fff",
        border: "1px solid #e5e7eb",
        borderRadius: "12px",
        padding: "20px",
        boxShadow: "0 1px 3px rgba(0,0,0,0.07)",
      }}
    >
      <div style={{ fontSize: "1.5rem", marginBottom: "8px" }}>{icon}</div>
      <h2 style={{ fontSize: "1rem", fontWeight: 600, marginBottom: "8px" }}>
        {title}
      </h2>
      <ul
        style={{
          margin: 0,
          padding: "0 0 0 16px",
          color: "#6b7280",
          fontSize: "0.875rem",
        }}
      >
        {items.map((item) => (
          <li key={item}>{item}</li>
        ))}
      </ul>
    </div>
  );
}
