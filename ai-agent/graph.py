# ai-agent/graph.py
from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.types import Command
from .agents.router import router_agent
from .agents.retriever import retriever_agent
from .agents.reranker import reranker_agent
from .agents.persona import persona_agent
from .agents.critic import critic_agent
from .agents.memory_manager import memory_agent
from .agents.tools.calendly_agent import calendly_agent
from .agents.tools.email_agent import email_agent
from .agents.tools.notes_agent import notes_agent

def build_graph(checkpointer=None):
    builder = StateGraph(MessagesState)
    # Add nodes
    builder.add_node(memory_agent)
    builder.add_node(router_agent)
    builder.add_node(retriever_agent)
    builder.add_node(reranker_agent)
    builder.add_node(persona_agent)
    builder.add_node(critic_agent)
    builder.add_node(notes_agent)
    # Tools (can be added as nodes for direct routing)
    builder.add_node(calendly_agent)
    builder.add_node(email_agent)
    # Edges (main linear flow)
    builder.add_edge(START, "memory_agent")
    builder.add_edge("memory_agent", "router_agent")
    builder.add_edge("router_agent", "retriever_agent")
    builder.add_edge("retriever_agent", "reranker_agent")
    builder.add_edge("reranker_agent", "persona_agent")
    builder.add_edge("persona_agent", "critic_agent")
    builder.add_edge("critic_agent", END)
    # Tools are callable via router dynamic goto
    graph = builder.compile(checkpointer=checkpointer)
    return graph

if __name__ == "__main__":
    # demo runner
    g = build_graph()
    print("Graph built.")
