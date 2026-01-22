"""
Core Agent System - Advanced agentic AI framework
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Callable, Optional
from datetime import datetime
import json


@dataclass
class ToolDefinition:
    """Defines a tool an agent can use"""
    name: str
    description: str
    func: Callable
    params: dict = field(default_factory=dict)


@dataclass
class Message:
    """Conversation message"""
    role: str
    content: str
    timestamp: datetime = field(default_factory=datetime.now)


@dataclass
class AgentMetrics:
    """Tracks agent performance"""
    total_queries: int = 0
    successful_queries: int = 0
    avg_confidence: float = 0.0
    tools_used: dict = field(default_factory=dict)
    avg_response_time: float = 0.0


class AgentMemory:
    """Stores and retrieves agent context"""
    def __init__(self, max_history: int = 10):
        self.max_history = max_history
        self.messages: list[Message] = []
        self.context_facts: dict = {}

    def add_message(self, role: str, content: str):
        """Add message to history"""
        self.messages.append(Message(role=role, content=content))
        if len(self.messages) > self.max_history:
            self.messages.pop(0)

    def set_fact(self, key: str, value: Any):
        """Store contextual fact"""
        self.context_facts[key] = value

    def get_fact(self, key: str) -> Optional[Any]:
        """Retrieve contextual fact"""
        return self.context_facts.get(key)

    def get_context(self) -> str:
        """Get formatted conversation context"""
        if not self.messages:
            return "No previous context"
        return "\n".join([f"{m.role}: {m.content}" for m in self.messages[-3:]])

    def clear(self):
        """Clear memory"""
        self.messages.clear()
        self.context_facts.clear()


class Agent(ABC):
    """Base agent class with memory, tools, and metrics"""

    def __init__(self, name: str, description: str, keywords: list[str]):
        self.name = name
        self.description = description
        self.keywords = keywords
        self.memory = AgentMemory()
        self.metrics = AgentMetrics()
        self.tools: dict[str, ToolDefinition] = {}
        self.specialization: float = 1.0

    def register_tool(self, tool: ToolDefinition):
        """Register a tool this agent can use"""
        self.tools[tool.name] = tool

    def calculate_relevance_score(self, query: str) -> float:
        """Calculate how relevant this agent is to a query (0-1)"""
        query_lower = query.lower()
        keyword_matches = sum(1 for kw in self.keywords if kw in query_lower)
        max_keywords = len(self.keywords)
        return min(1.0, (keyword_matches / max_keywords) * self.specialization) if max_keywords > 0 else 0.1

    @abstractmethod
    def handle(self, query: str) -> dict[str, Any]:
        """
        Handle a query and return response
        Returns: {
            'response': str,
            'confidence': float (0-1),
            'tools_used': list[str],
            'reasoning': str
        }
        """
        pass

    def update_metrics(self, confidence: float, tools_used: list[str], success: bool = True):
        """Update agent metrics"""
        self.metrics.total_queries += 1
        if success:
            self.metrics.successful_queries += 1
        self.metrics.avg_confidence = (self.metrics.avg_confidence + confidence) / 2

        for tool in tools_used:
            self.metrics.tools_used[tool] = self.metrics.tools_used.get(tool, 0) + 1

    def get_metrics_summary(self) -> dict:
        """Get metrics summary"""
        success_rate = (self.metrics.successful_queries / self.metrics.total_queries * 100) if self.metrics.total_queries > 0 else 0
        return {
            'agent': self.name,
            'total_queries': self.metrics.total_queries,
            'success_rate': f"{success_rate:.1f}%",
            'avg_confidence': f"{self.metrics.avg_confidence:.2f}",
            'tools_used': self.metrics.tools_used
        }


class CodeAgent(Agent):
    """Specializes in programming and coding questions"""

    def __init__(self):
        super().__init__(
            "CodeAgent",
            "Handles programming, debugging, and code optimization questions",
            ["code", "python", "javascript", "function", "debug", "error", "syntax", "algorithm", "java", "cpp", "rust"]
        )
        self.specialization = 1.0

    def handle(self, query: str) -> dict[str, Any]:
        """Handle code-related queries"""
        self.memory.add_message("user", query)

        confidence = self.calculate_relevance_score(query)
        tools_used = []

        response = f"I'll analyze your code query: '{query}'\n\n"

        if "debug" in query.lower():
            response += "For debugging, I recommend:\n1. Add print statements\n2. Use a debugger\n3. Check variable types\n4. Review error messages"
            tools_used.append("debugger")
        elif "optimize" in query.lower():
            response += "Optimization tips:\n1. Use efficient algorithms (Big O analysis)\n2. Cache results\n3. Minimize loops\n4. Use built-in functions"
            tools_used.append("profiler")
        else:
            response += "I can help with:\n- Syntax questions\n- Algorithm design\n- Code reviews\n- Performance optimization\n- Debugging strategies"

        self.memory.add_message("assistant", response)
        self.update_metrics(confidence, tools_used)

        return {
            'response': response,
            'confidence': confidence,
            'tools_used': tools_used,
            'reasoning': f"Matched on keywords: {', '.join(kw for kw in self.keywords if kw in query.lower())}"
        }


class AnalysisAgent(Agent):
    """Specializes in analysis, explanations, and research"""

    def __init__(self):
        super().__init__(
            "AnalysisAgent",
            "Handles explanations, analysis, and technical documentation",
            ["analyze", "explain", "what", "how", "why", "summary", "research", "understand", "concept"]
        )
        self.specialization = 0.95

    def handle(self, query: str) -> dict[str, Any]:
        """Handle analysis queries"""
        self.memory.add_message("user", query)

        confidence = self.calculate_relevance_score(query)
        tools_used = ["research"]

        response = f"Analyzing: '{query}'\n\n"
        response += "Analysis framework:\n"
        response += "1. Core concept - What is it?\n"
        response += "2. Context - Where is it used?\n"
        response += "3. Benefits - What are the advantages?\n"
        response += "4. Challenges - What are the limitations?\n"
        response += "5. Comparison - How does it relate to similar concepts?"

        self.memory.add_message("assistant", response)
        self.update_metrics(confidence, tools_used)

        return {
            'response': response,
            'confidence': confidence,
            'tools_used': tools_used,
            'reasoning': "Detailed analysis approach applied"
        }


class CreativeAgent(Agent):
    """Specializes in creative writing and content generation"""

    def __init__(self):
        super().__init__(
            "CreativeAgent",
            "Handles creative writing, storytelling, and content generation",
            ["story", "poem", "write", "creative", "imagine", "describe", "narrative", "fiction", "content"]
        )
        self.specialization = 0.9

    def handle(self, query: str) -> dict[str, Any]:
        """Handle creative queries"""
        self.memory.add_message("user", query)

        confidence = self.calculate_relevance_score(query)
        tools_used = ["content_generator"]

        response = f"Creating content for: '{query}'\n\n"

        if "story" in query.lower():
            response += "Story framework:\n1. Setting - Where and when?\n2. Characters - Who are they?\n3. Conflict - What's the problem?\n4. Resolution - How is it solved?"
        elif "poem" in query.lower():
            response += "Poem options:\n- Sonnet (14 lines, structured rhyme)\n- Free verse (no structure)\n- Haiku (5-7-5 syllables)\n- Acrostic (first letters spell word)"
        else:
            response += "Creative approach:\n1. Brainstorm ideas\n2. Outline structure\n3. Draft content\n4. Refine and polish"

        self.memory.add_message("assistant", response)
        self.update_metrics(confidence, tools_used)

        return {
            'response': response,
            'confidence': confidence,
            'tools_used': tools_used,
            'reasoning': "Creative writing framework applied"
        }
