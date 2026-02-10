from fastapi import FastAPI
from dotenv import load_dotenv

from graph.agent_graph import build_graph
from memory.memory_manager import MemoryManager
from memory.vector_memory import VectorMemory

load_dotenv()

app = FastAPI(
    title="Agentic AI Copilot Backend",
    description="Backend API for Agentic AI project",
    version="0.1.0"
)

agent_graph = build_graph()
memory = MemoryManager()
vector_memory = VectorMemory()


@app.get("/")
def root():
    return {"message": "Agentic AI Backend is running successfully"}


@app.get("/health")
def health_check():
    return {"status": "OK"}


@app.post("/run-agent")
def run_agent(goal: str):
    result = agent_graph.invoke(
        {
            "goal": goal,
            "plan": "",
            "execution_result": ""
        }
    )
    return result


@app.get("/memory")
def get_memory():
    return memory.get_all_runs()


@app.get("/vector-search")
def vector_search(query: str):
    results = vector_memory.search(query)
    return {"query": query, "results": results}
