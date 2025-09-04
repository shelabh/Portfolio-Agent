#!/usr/bin/env python3
"""
Simple Graph Viewer - No imports needed
"""

def show_graph():
    """Show the AI Agent graph structure"""
    
    print("🎨 AI Agent Graph Visualization")
    print("=" * 50)
    
    # Main pipeline flow
    print("\n📊 Main Pipeline Flow:")
    print("-" * 30)
    
    pipeline = """
    ┌─────────────┐
    │    START    │
    └──────┬──────┘
           │
           ▼
    ┌─────────────┐
    │   Memory    │
    │   Manager   │
    └──────┬──────┘
           │
           ▼
    ┌─────────────┐
    │   Router    │
    │   Agent     │
    └──────┬──────┘
           │
           ▼
    ┌─────────────┐
    │  Retriever  │
    │   Agent     │
    └──────┬──────┘
           │
           ▼
    ┌─────────────┐
    │  Reranker   │
    │   Agent     │
    └──────┬──────┘
           │
           ▼
    ┌─────────────┐
    │   Persona   │
    │   Agent     │
    └──────┬──────┘
           │
           ▼
    ┌─────────────┐
    │   Critic    │
    │   Agent     │
    └──────┬──────┘
           │
           ▼
    ┌─────────────┐
    │     END     │
    └─────────────┘
    """
    
    print(pipeline)
    
    # Router decision tree
    print("\n🌳 Router Decision Tree:")
    print("-" * 30)
    
    decision_tree = """
    User Input
        │
        ▼
    ┌─────────────┐
    │   Router    │
    │   Agent     │
    └──────┬──────┘
           │
           ├─ "tool" ──► Tool Agents
           │              ├─ Calendly Agent
           │              ├─ Email Agent
           │              └─ Notes Agent
           │
           ├─ "retriever" ──► RAG Pipeline
           │                  ├─ Retriever Agent
           │                  ├─ Reranker Agent
           │                  ├─ Persona Agent
           │                  └─ Critic Agent
           │
           └─ "direct" ──► Direct LLM Response
    """
    
    print(decision_tree)
    
    # Tool agents
    print("\n🔧 Tool Agents:")
    print("-" * 30)
    
    tools = """
    ┌─────────────┐
    │   Router    │
    └──────┬──────┘
           │
           ├───► ┌─────────────┐
           │     │  Calendly   │
           │     │   Agent     │
           │     │             │
           │     │ • Schedule  │
           │     │ • Availability
           │     └─────────────┘
           │
           ├───► ┌─────────────┐
           │     │   Email     │
           │     │   Agent     │
           │     │             │
           │     │ • Draft     │
           │     │ • Send      │
           │     └─────────────┘
           │
           └───► ┌─────────────┐
                 │   Notes     │
                 │   Agent     │
                 │             │
                 │ • Log       │
                 │ • Store     │
                 └─────────────┘
    """
    
    print(tools)
    
    # Agent responsibilities
    print("\n👥 Agent Responsibilities:")
    print("-" * 30)
    
    agents = {
        "Memory Manager": "Fetches user context and past interactions",
        "Router": "Classifies intent: tool/retriever/direct",
        "Retriever": "Searches vector database for relevant docs",
        "Reranker": "Re-orders retrieved docs by relevance",
        "Persona": "Generates formal response with citations",
        "Critic": "Validates response for accuracy",
        "Calendly": "Handles scheduling requests",
        "Email": "Drafts and sends emails",
        "Notes": "Logs interactions to memory"
    }
    
    for agent, description in agents.items():
        print(f"• {agent}: {description}")
    
    # Mermaid diagram
    print("\n🌐 Mermaid Diagram (copy to https://mermaid.live/):")
    print("-" * 50)
    
    mermaid = """
graph TD
    A[START] --> B[Memory Manager]
    B --> C[Router Agent]
    
    C -->|tool| D[Tool Agents]
    C -->|retriever| E[Retriever Agent]
    C -->|direct| F[Direct Response]
    
    D --> D1[Calendly Agent]
    D --> D2[Email Agent]
    D --> D3[Notes Agent]
    
    E --> G[Reranker Agent]
    G --> H[Persona Agent]
    H --> I[Critic Agent]
    I --> J[Notes Agent]
    
    D1 --> K[END]
    D2 --> K
    D3 --> K
    F --> K
    J --> K
    
    style A fill:#e1f5fe
    style K fill:#e8f5e8
    style C fill:#fff3e0
    style D fill:#f3e5f5
    style E fill:#e3f2fd
    style I fill:#ffebee
    """
    
    print(mermaid)
    
    print("\n" + "=" * 50)
    print("✅ Graph visualization complete!")
    print("💡 Copy the Mermaid code above to https://mermaid.live/ for interactive visualization")

if __name__ == "__main__":
    show_graph()
