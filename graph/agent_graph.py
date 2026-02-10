from typing import TypedDict
from langgraph.graph import StateGraph, END

from agents.planner_agent import PlannerAgent
from agents.executor_agent import ExecutorAgent
from memory.memory_manager import MemoryManager
from memory.vector_memory import VectorMemory


class AgentState(TypedDict):
    goal: str
    plan: str
    execution_result: str


planner = PlannerAgent()
executor = ExecutorAgent()
memory = MemoryManager()
vector_memory = VectorMemory()


def planner_node(state: AgentState) -> AgentState:
    plan = planner.plan(state["goal"])
    return {
        "goal": state["goal"],
        "plan": plan,
        "execution_result": ""
    }


def executor_node(state: AgentState) -> AgentState:
    result = executor.execute(state["plan"])

    run_data = {
        "goal": state["goal"],
        "plan": state["plan"],
        "execution_result": result
    }

    # Save to JSON memory
    memory.save_run(run_data)

    # Save to Vector memory
    vector_memory.add_run(run_data)

    return run_data


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("planner", planner_node)
    graph.add_node("executor", executor_node)

    graph.set_entry_point("planner")
    graph.add_edge("planner", "executor")
    graph.add_edge("executor", END)

    return graph.compile()
