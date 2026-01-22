"""
CLI Interface - Interactive agent router
"""
import json
from router import AgentRouter
from llm_integration import LLMIntegration


class AgentRouterCLI:
    """CLI interface for the agent router"""

    def __init__(self):
        self.router = AgentRouter()
        self.llm = LLMIntegration()
        self.verbose = False

    def print_header(self):
        print("\n" + "=" * 60)
        print("     Advanced Agent Router System")
        print("=" * 60)

    def print_result(self, result: dict):
        """Pretty print routing result"""
        print(f"\n[SELECTED AGENT] {result['agent']}")
        print(f"[CONFIDENCE] {result['confidence']}")
        print(f"[TOOLS USED] {', '.join(result['tools_used']) or 'None'}")

        print(f"\n[RESPONSE]\n{result['response']}")

        if self.verbose:
            print(f"\n[REASONING] {result['reasoning']}")
            print(f"\n[ROUTING SCORE DETAILS]")
            for agent_name, scores in result['all_scores'].items():
                print(f"  {agent_name}:")
                print(f"    Score: {scores['score']}")
                print(f"    Relevance: {scores['relevance']}")
                print(f"    Total Queries: {scores['total_queries']}")

    def interactive_mode(self):
        """Run interactive mode"""
        self.print_header()
        print("\nCommands:")
        print("  'q' - Quit")
        print("  'stats' - Show agent statistics")
        print("  'history' - Show routing history")
        print("  'verbose' - Toggle verbose output")
        print("  'clear' - Clear LLM memory")
        print("  Or enter a query to route\n")

        while True:
            try:
                query = input("\nEnter query: ").strip()

                if not query:
                    continue
                elif query.lower() == 'q':
                    print("Goodbye!")
                    break
                elif query.lower() == 'stats':
                    self.router.print_stats()
                elif query.lower() == 'history':
                    self._print_history()
                elif query.lower() == 'verbose':
                    self.verbose = not self.verbose
                    print(f"Verbose: {self.verbose}")
                elif query.lower() == 'clear':
                    self.llm.clear_history()
                    print("LLM memory cleared")
                else:
                    result = self.router.route(query)
                    self.print_result(result)

            except KeyboardInterrupt:
                print("\n\nInterrupted. Goodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")

    def _print_history(self):
        """Print routing history"""
        history = self.router.get_routing_history(limit=5)
        if not history:
            print("\nNo history yet")
            return

        print("\n--- Recent Routing History (last 5) ---")
        for i, entry in enumerate(history, 1):
            print(f"\n{i}. Query: {entry['query']}")
            print(f"   Agent: {entry['selected_agent']}")
            print(f"   Confidence: {entry['confidence']}")

    def demo_mode(self):
        """Run demo with predefined queries"""
        self.print_header()

        demo_queries = [
            "How do I fix a Python TypeError?",
            "Write me a short sci-fi story",
            "Explain how machine learning works",
            "Debug my JavaScript async function",
            "Create a poem about the ocean",
            "What is a neural network?",
            "Optimize my SQL query",
            "Tell me about quantum computing"
        ]

        print("\n[DEMO MODE] Running with sample queries...\n")

        for i, query in enumerate(demo_queries, 1):
            print(f"\n{'='*60}")
            print(f"Query {i}: {query}")
            print('='*60)

            result = self.router.route(query)
            self.print_result(result)

            print(f"\n[SCORING BREAKDOWN]")
            for agent_name, scores in result['all_scores'].items():
                print(f"  {agent_name}: {scores['score']} (Relevance: {scores['relevance']})")

        print("\n\n[FINAL STATISTICS]")
        self.router.print_stats()

    def test_llm_mode(self):
        """Test LLM integration"""
        if not self.llm.is_available():
            print("\nError: ANTHROPIC_API_KEY not set in environment")
            print("Set it with: export ANTHROPIC_API_KEY='your-key'")
            return

        print("\nTesting LLM Integration...")
        test_query = "What is recursion in programming?"

        print(f"\nQuery: {test_query}")
        response = self.llm.get_agent_response("CodeAgent", test_query)
        print(f"CodeAgent Response:\n{response}")

        print("\n" + "="*60)
        test_query2 = "Tell me about machine learning"
        print(f"\nQuery: {test_query2}")
        response2 = self.llm.get_agent_response("AnalysisAgent", test_query2)
        print(f"AnalysisAgent Response:\n{response2}")


def main():
    """Main entry point"""
    import sys

    cli = AgentRouterCLI()

    if len(sys.argv) > 1:
        if sys.argv[1] == "demo":
            cli.demo_mode()
        elif sys.argv[1] == "llm":
            cli.test_llm_mode()
        else:
            print("Usage:")
            print("  python cli.py        - Interactive mode")
            print("  python cli.py demo   - Run demo with sample queries")
            print("  python cli.py llm    - Test LLM integration")
    else:
        cli.interactive_mode()


if __name__ == "__main__":
    main()
