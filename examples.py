"""
Examples - Demonstrates different ways to use the agent router
"""
from router import AgentRouter
from agent import Agent, CodeAgent
from config import RouterConfig


def example_1_basic_routing():
    """Example 1: Basic query routing"""
    print("\n=== Example 1: Basic Query Routing ===\n")

    router = AgentRouter()

    # Simple routing
    result = router.route("How do I write a Python function?")

    print(f"Query: How do I write a Python function?")
    print(f"Selected Agent: {result['agent']}")
    print(f"Confidence: {result['confidence']}")
    print(f"Response:\n{result['response']}\n")


def example_2_multiple_queries():
    """Example 2: Routing multiple queries and analyzing patterns"""
    print("\n=== Example 2: Multiple Queries with Stats ===\n")

    router = AgentRouter()

    queries = [
        "Debug my JavaScript function",
        "Write a poem about love",
        "Explain blockchain technology",
        "Optimize my database query",
        "Tell me a funny story"
    ]

    for query in queries:
        result = router.route(query)
        print(f"Q: {query}")
        print(f"A: {result['agent']} (Confidence: {result['confidence']})\n")

    # Show final statistics
    print("\n--- Final Statistics ---")
    router.print_stats()


def example_3_agent_memory():
    """Example 3: Using agent memory for context"""
    print("\n=== Example 3: Agent Memory and Context ===\n")

    code_agent = CodeAgent()

    # Simulate a conversation
    queries = [
        "What is a decorator in Python?",
        "How do I use it with functions?",
        "Can you show me an example?"
    ]

    for query in queries:
        result = code_agent.handle(query)
        print(f"User: {query}")
        print(f"Agent: {result['response'][:100]}...\n")

    # Check agent memory
    print("Agent Memory Context:")
    print(code_agent.memory.get_context())
    print()


def example_4_custom_agent():
    """Example 4: Creating and using a custom agent"""
    print("\n=== Example 4: Custom Agent ===\n")

    class MathAgent(Agent):
        def __init__(self):
            super().__init__(
                "MathAgent",
                "Handles mathematical questions and calculations",
                ["math", "calculate", "equation", "solve", "algebra", "geometry"]
            )

        def handle(self, query: str) -> dict:
            confidence = self.calculate_relevance_score(query)

            response = f"Math Analysis:\nQuestion: {query}\n"
            response += "Approach:\n1. Identify the problem type\n"
            response += "2. Select appropriate method\n"
            response += "3. Work through step-by-step\n"
            response += "4. Verify the solution"

            self.memory.add_message("user", query)
            self.memory.add_message("assistant", response)
            self.update_metrics(confidence, ["calculator"])

            return {
                'response': response,
                'confidence': confidence,
                'tools_used': ["calculator"],
                'reasoning': "Mathematical problem-solving approach"
            }

    # Add custom agent to router
    router = AgentRouter()
    router.add_agent(MathAgent())

    # Test it
    result = router.route("Solve the equation: 2x + 5 = 15")

    print(f"Query: Solve the equation: 2x + 5 = 15")
    print(f"Selected Agent: {result['agent']}")
    print(f"Response:\n{result['response']}\n")


def example_5_load_balancing():
    """Example 5: Observing load balancing in action"""
    print("\n=== Example 5: Load Balancing ===\n")

    router = AgentRouter()

    # Route ambiguous queries that could go to any agent
    ambiguous_queries = [
        "Tell me something",
        "What do you think?",
        "Help me",
        "I need assistance",
        "Can you help?"
    ] * 2  # Repeat to see load balancing effect

    for query in ambiguous_queries:
        result = router.route(query)
        print(f"Query: {query} -> {result['agent']}")

    print("\n--- Load Distribution ---")
    for agent in router.agents:
        print(f"{agent.name}: {agent.metrics.total_queries} queries")


def example_6_fallback():
    """Example 6: Fallback routing for low confidence"""
    print("\n=== Example 6: Fallback Routing ===\n")

    router = AgentRouter()

    # Query with no clear match
    result = router.route_with_fallback("Quantum computing explained")

    print(f"Query: Quantum computing explained")
    print(f"Selected Agent: {result['agent']}")
    print(f"Confidence: {result['confidence']}")
    print(f"Fallback Used: {result['fallback_used']}\n")


def example_7_routing_history():
    """Example 7: Analyzing routing history"""
    print("\n=== Example 7: Routing History ===\n")

    router = AgentRouter()

    # Generate some routing history
    test_queries = [
        "How do I fix a bug?",
        "Write a short story",
        "Explain AI",
        "Debug async code",
        "Create a poem"
    ]

    for query in test_queries:
        router.route(query)

    # Display history
    history = router.get_routing_history(limit=10)
    print("Recent Routing Decisions:")
    for i, entry in enumerate(history, 1):
        print(f"{i}. '{entry['query'][:40]}...' -> {entry['selected_agent']}")


def example_8_configuration():
    """Example 8: Using configuration"""
    print("\n=== Example 8: Configuration ===\n")

    config = RouterConfig(
        enable_load_balancing=True,
        enable_fallback=True,
        fallback_confidence_threshold=0.25,
        agent_memory_max_history=15
    )

    print("Router Configuration:")
    for key, value in config.to_dict().items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    example_1_basic_routing()
    example_2_multiple_queries()
    example_3_agent_memory()
    example_4_custom_agent()
    example_5_load_balancing()
    example_6_fallback()
    example_7_routing_history()
    example_8_configuration()

    print("\n=== All Examples Complete ===\n")
