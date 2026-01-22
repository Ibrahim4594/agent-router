"""
Configuration - Settings for the agent router
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class RouterConfig:
    """Configuration for the agent router"""

    # Load balancing
    enable_load_balancing: bool = True
    load_balance_weight: float = 0.2  # Max 20% impact from load

    # Fallback settings
    enable_fallback: bool = True
    fallback_confidence_threshold: float = 0.3

    # Memory settings
    agent_memory_max_history: int = 10
    routing_history_max_size: int = 100

    # LLM settings
    llm_model: str = "claude-3-5-sonnet-20241022"
    llm_max_tokens: int = 500
    llm_timeout: int = 30

    # Scoring weights
    relevance_weight: float = 1.0
    success_rate_bonus_weight: float = 0.1
    load_factor_weight: float = 0.2

    @staticmethod
    def from_env():
        """Load configuration from environment variables"""
        import os

        return RouterConfig(
            enable_load_balancing=os.getenv("ENABLE_LOAD_BALANCING", "true").lower() == "true",
            llm_model=os.getenv("LLM_MODEL", "claude-3-5-sonnet-20241022"),
            llm_max_tokens=int(os.getenv("LLM_MAX_TOKENS", "500")),
            fallback_confidence_threshold=float(os.getenv("FALLBACK_THRESHOLD", "0.3")),
        )

    def to_dict(self) -> dict:
        """Convert config to dictionary"""
        return {
            "load_balancing": self.enable_load_balancing,
            "fallback_enabled": self.enable_fallback,
            "memory_max_history": self.agent_memory_max_history,
            "llm_model": self.llm_model,
        }


# Default configuration instance
DEFAULT_CONFIG = RouterConfig()
