"""
Advanced Agent Router - Intelligent query routing with scoring
"""
from typing import Optional
from agent import Agent, CodeAgent, AnalysisAgent, CreativeAgent
import json


class AgentRouter:
    """Routes queries to agents with confidence scoring and load balancing"""

    def __init__(self):
        self.agents: list[Agent] = [
            CodeAgent(),
            CreativeAgent(),
            AnalysisAgent()
        ]
        self.routing_history = []
        self.load_balance = True

    def calculate_routing_score(self, agent: Agent, query: str) -> tuple[float, str]:
        """
        Calculate comprehensive routing score
        Returns: (score, reasoning)
        """
        relevance = agent.calculate_relevance_score(query)

        # Load balancing: prefer less-used agents
        if self.load_balance:
            total_queries = sum(a.metrics.total_queries for a in self.agents) or 1
            agent_load = agent.metrics.total_queries / total_queries if total_queries > 0 else 0.33
            load_factor = 1 - (agent_load * 0.2)  # Max 20% impact from load
        else:
            load_factor = 1.0

        # Success rate bonus
        success_rate = (agent.metrics.successful_queries / agent.metrics.total_queries) if agent.metrics.total_queries > 0 else 0.5
        success_bonus = 1 + (success_rate * 0.1)  # Max 10% bonus

        final_score = relevance * load_factor * success_bonus

        reasoning = (f"Relevance: {relevance:.2f}, Load factor: {load_factor:.2f}, "
                    f"Success bonus: {success_bonus:.2f}")

        return final_score, reasoning

    def route(self, query: str) -> dict:
        """
        Route query to best agent with detailed reasoning
        Returns: {
            'agent': Agent,
            'response': str,
            'confidence': float,
            'all_scores': dict,
            'reasoning': str
        }
        """
        all_scores = {}
        best_agent = None
        best_score = -1
        best_reasoning = ""

        # Score all agents
        for agent in self.agents:
            score, reasoning = self.calculate_routing_score(agent, query)
            all_scores[agent.name] = {
                'score': f"{score:.3f}",
                'relevance': f"{agent.calculate_relevance_score(query):.2f}",
                'total_queries': agent.metrics.total_queries,
                'reasoning': reasoning
            }

            if score > best_score:
                best_score = score
                best_agent = agent
                best_reasoning = reasoning

        if best_agent is None:
            best_agent = self.agents[2]  # Default to AnalysisAgent

        # Get response from best agent
        agent_response = best_agent.handle(query)

        # Record routing
        self.routing_history.append({
            'query': query,
            'selected_agent': best_agent.name,
            'confidence': agent_response['confidence'],
            'scores': all_scores
        })

        return {
            'agent': best_agent.name,
            'response': agent_response['response'],
            'confidence': f"{agent_response['confidence']:.2f}",
            'tools_used': agent_response['tools_used'],
            'reasoning': agent_response['reasoning'],
            'routing_reasoning': best_reasoning,
            'all_scores': all_scores
        }

    def route_with_fallback(self, query: str, max_attempts: int = 2) -> dict:
        """
        Route with fallback to second-best agent if confidence is low
        """
        result = self.route(query)

        confidence = float(result['confidence'])
        if confidence < 0.3 and max_attempts > 1:
            # Try with another agent
            temp_metrics = result
            result = self.route(query)
            result['fallback_used'] = True
            result['initial_attempt'] = temp_metrics

        else:
            result['fallback_used'] = False

        return result

    def add_agent(self, agent: Agent):
        """Add custom agent to router"""
        self.agents.append(agent)

    def get_agent_stats(self) -> list[dict]:
        """Get statistics for all agents"""
        return [agent.get_metrics_summary() for agent in self.agents]

    def get_routing_history(self, limit: int = 10) -> list[dict]:
        """Get recent routing history"""
        return self.routing_history[-limit:]

    def print_stats(self):
        """Print agent statistics"""
        print("\n--- Agent Statistics ---")
        for stats in self.get_agent_stats():
            print(f"\n{stats['agent']}:")
            print(f"  Total Queries: {stats['total_queries']}")
            print(f"  Success Rate: {stats['success_rate']}")
            print(f"  Avg Confidence: {stats['avg_confidence']}")
            print(f"  Tools Used: {stats['tools_used']}")
