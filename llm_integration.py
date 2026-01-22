"""
LLM Integration - Claude API integration for agent responses
"""
import os
from typing import Optional
from anthropic import Anthropic

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


class LLMIntegration:
    """Handles Claude API calls for agent responses"""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        self.client = Anthropic(api_key=self.api_key) if self.api_key else None
        self.conversation_history = []

    def is_available(self) -> bool:
        """Check if API is available"""
        return self.client is not None

    def get_agent_response(self, agent_name: str, query: str, context: str = "") -> str:
        """
        Get LLM response for an agent
        """
        if not self.is_available():
            return f"[No API Key] {agent_name} would respond to: {query}"

        system_prompt = self._get_system_prompt(agent_name)
        if context:
            system_prompt += f"\n\nConversation context:\n{context}"

        try:
            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=500,
                system=system_prompt,
                messages=[
                    {"role": "user", "content": query}
                ]
            )
            return message.content[0].text
        except Exception as e:
            return f"[API Error] {str(e)}"

    def _get_system_prompt(self, agent_name: str) -> str:
        """Get specialized system prompt for each agent"""
        prompts = {
            "CodeAgent": """You are an expert programming assistant. Help users with:
- Code debugging and optimization
- Algorithm design and analysis
- Language-specific best practices
- Performance optimization
Be concise and provide practical solutions with code examples when relevant.""",

            "CreativeAgent": """You are a creative writing expert. Help users with:
- Story and narrative development
- Poetry and creative content
- Character development
- Creative brainstorming
Use vivid language and encourage imagination.""",

            "AnalysisAgent": """You are an analytical expert. Help users by:
- Breaking down complex concepts
- Explaining technical topics clearly
- Providing structured analysis
- Offering comparisons and insights
Use clear structure and provide multiple perspectives."""
        }
        return prompts.get(agent_name, "You are a helpful AI assistant.")

    def chat_with_memory(self, agent_name: str, query: str) -> str:
        """Get response while maintaining conversation history"""
        if not self.is_available():
            return f"[No API] {agent_name} response: {query}"

        system_prompt = self._get_system_prompt(agent_name)

        self.conversation_history.append({"role": "user", "content": query})

        try:
            message = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=500,
                system=system_prompt,
                messages=self.conversation_history
            )
            response = message.content[0].text
            self.conversation_history.append({"role": "assistant", "content": response})
            return response
        except Exception as e:
            return f"[API Error] {str(e)}"

    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history.clear()
