"""
Agent and Swarm Orchestration Engine
"""
from typing import List, Callable, Dict, Any

class Tool:
    def __init__(self, name: str, description: str, fn: Callable):
        self.name = name
        self.description = description
        self.fn = fn

    def execute(self, *args, **kwargs):
        return self.fn(*args, **kwargs)

class Agent:
    def __init__(self, name: str, role: str, instructions: str = "", tools: List[Tool] = None):
        self.name = name
        self.role = role
        self.instructions = instructions
        self.tools = tools or []
        self.memory = []

    def log(self, message: str):
        self.memory.append(message)

    def run(self, task: str) -> Dict[str, Any]:
        self.log(f"Received task: {task}")
        return {
            "agent": self.name,
            "role": self.role,
            "status": "completed",
            "output": f"Executed [{task}] using role [{self.role}] with {len(self.tools)} tools."
        }

class Swarm:
    def __init__(self, name: str = "ElnemerSwarm"):
        self.name = name
        self.agents: List[Agent] = []

    def add_agent(self, agent: Agent):
        self.agents.append(agent)

    def broadcast(self, task: str) -> List[Dict[str, Any]]:
        return [agent.run(task) for agent in self.agents]
