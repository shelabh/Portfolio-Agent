# backend/app/services/session_manager.py
import uuid
import asyncio
from typing import Dict, Any
from langgraph.graph import MessagesState
from ..config import settings
# Removed unused import - using direct ai-agent import below

# Import ai-agent graph - adjust path based on your project structure
import sys
import os
from pathlib import Path

# Add ai-agent to Python path
project_root = Path(__file__).parent.parent.parent.parent
ai_agent_path = project_root / "ai-agent"
if str(ai_agent_path) not in sys.path:
    sys.path.insert(0, str(ai_agent_path))

try:
    from graph import build_graph as build_agent_graph
except ImportError:
    try:
        from ai_agent.graph import build_graph as build_agent_graph
    except ImportError:
        raise ImportError("Could not import ai-agent graph. Make sure ai-agent folder is in the project root.")

# Simple in-memory session registry. For production, use Redis or DB-backed checkpointer.
_sessions: Dict[str, Dict[str, Any]] = {}

class SessionManager:
    def __init__(self):
        # build graph once (with checkpointer) and reuse compiled graph object where appropriate
        self.graph = build_agent_graph(checkpointer=None)
        self.lock = asyncio.Lock()

    async def new_session(self, user_id: str | None = None) -> str:
        sid = uuid.uuid4().hex
        _sessions[sid] = {"user_id": user_id, "state": None}
        return sid

    async def run_session_once(self, session_id: str, user_message: str, metadata: dict = None) -> dict:
        """
        Create a MessagesState, inject message, run the graph and return outputs.
        This is a synchronous graph call wrapped in a threadpool to avoid blocking event loop.
        """
        from langgraph.graph import MessagesState  # safe late import

        if session_id not in _sessions:
            await self.new_session(None)
        # build initial state
        state = MessagesState()
        state.messages = [{"role": "user", "content": user_message}]
        if metadata:
            for k, v in metadata.items():
                setattr(state, k, v)

        loop = asyncio.get_running_loop()
        # run graph.execute in thread pool to avoid blocking (langgraph run may be sync)
        def run_graph():
            # the exact API to run depends on langgraph version; try 'run' or 'execute'
            try:
                res = self.graph.run(state)  # preferred if available
                return state
            except Exception:
                # fallback to execute/compile/run variations
                try:
                    self.graph.execute(state)
                    return state
                except Exception as ex:
                    raise

        new_state = await loop.run_in_executor(None, run_graph)
        # collect outputs we expect (notes: agent sets final_answer / note_id etc.)
        out = {}
        if hasattr(new_state, "final_answer"):
            out["final_answer"] = getattr(new_state, "final_answer")
        if hasattr(new_state, "candidate_answer"):
            out["candidate_answer"] = getattr(new_state, "candidate_answer")
        # include additional state keys
        out.update({k: getattr(new_state, k) for k in ["retrieved", "ranked", "note_id"] if hasattr(new_state, k)})
        return out

session_manager = SessionManager()
