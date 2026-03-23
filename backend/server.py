import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from ag_ui_langgraph import LangGraphAgent, add_langgraph_fastapi_endpoint
from agent import graph

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

agui_agent = LangGraphAgent(
    name="reactAgent",
    graph=graph,
    config={"recursion_limit": 50},  # raised from default 25
)

add_langgraph_fastapi_endpoint(app, agui_agent, "/copilotkit")

@app.get("/health")
def health():
    return {"status": "ok"}

def main():
    uvicorn.run("server:app", host="0.0.0.0", port=8000, reload=False)

if __name__ == "__main__":
    main()
