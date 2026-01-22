# Quick Start Guide

Get up and running with Agent Router in 5 minutes.

## Installation

```bash
cd docker/
pip install -r requirements.txt
```

## 1. Try the Demo

See the framework in action with sample queries:

```bash
python cli.py demo
```

This runs 8 different queries through the router and shows statistics.

## 2. Interactive Mode

Have a conversation with the agent router:

```bash
python cli.py
```

Then try these commands:
- Type any question to route it
- `stats` - See agent performance metrics
- `history` - View recent routing decisions
- `verbose` - Get detailed scoring information
- `q` - Quit

Try these queries:
```
How do I debug Python code?
Write a short story about robots
Explain machine learning
```

## 3. Python API (Programmatic Usage)

```python
from router import AgentRouter

router = AgentRouter()

# Route a single query
result = router.route("How do I write Python code?")

print(f"Agent: {result['agent']}")
print(f"Response: {result['response']}")
```

## 4. Run the Examples

See 8 different use cases:

```bash
python examples.py
```

Includes:
- Basic routing
- Multiple queries with stats
- Agent memory usage
- Custom agent creation
- Load balancing
- Fallback routing
- Routing history
- Configuration

## 5. LLM Integration (Optional)

To get real AI responses from Claude API:

```bash
# Set your API key
export ANTHROPIC_API_KEY='sk-...'

# Test LLM integration
python cli.py llm
```

## Project Structure

- `agent.py` - Core agent classes with memory and metrics
- `router.py` - Intelligent routing with scoring
- `llm_integration.py` - Claude API integration
- `cli.py` - Interactive CLI
- `examples.py` - Usage examples
- `config.py` - Configuration management
- `README.md` - Full documentation

## Key Features

### Intelligent Routing
The router automatically selects the best agent based on:
- Keyword relevance to the query
- Agent workload (load balancing)
- Agent success rate

### Agent Memory
Each agent tracks conversation history and can reference previous context.

### Performance Metrics
See which agents are being used most and their success rates.

### Extensibility
Create custom agents in 10 lines of code.

## Creating a Custom Agent

```python
from agent import Agent
from router import AgentRouter

class MyAgent(Agent):
    def __init__(self):
        super().__init__(
            "MyAgent",
            "My agent description",
            ["keyword1", "keyword2", "keyword3"]
        )

    def handle(self, query):
        confidence = self.calculate_relevance_score(query)
        response = f"Processing: {query}"

        self.memory.add_message("user", query)
        self.memory.add_message("assistant", response)
        self.update_metrics(confidence, [])

        return {
            'response': response,
            'confidence': confidence,
            'tools_used': [],
            'reasoning': "Custom logic applied"
        }

# Add to router
router = AgentRouter()
router.add_agent(MyAgent())
result = router.route("Test query")
```

## Understanding Agent Routing

When you submit a query, here's what happens:

1. **Scoring**: Each agent gets a score based on:
   - Keyword matches (relevance)
   - How busy they are (load balancing)
   - Their past success rate

2. **Selection**: Best-scoring agent handles the query

3. **Response**: Agent processes query using specialized logic

4. **Tracking**: Metrics updated for future routing decisions

## Available Agents

### CodeAgent
- Handles: Programming, debugging, code optimization
- Keywords: code, python, javascript, debug, error, etc.

### CreativeAgent
- Handles: Writing, stories, poems, creative content
- Keywords: story, poem, write, creative, etc.

### AnalysisAgent
- Handles: Explanations, analysis, research
- Keywords: analyze, explain, what, how, why, etc.

## Tips

1. **Query Clarity**: More specific queries route better
   - Good: "How do I debug a Python exception?"
   - Okay: "Help with code"

2. **Custom Agents**: Add domain-specific agents for better performance
   - Math agent for math questions
   - Database agent for SQL questions
   - etc.

3. **Monitor Stats**: Use `stats` command to see agent performance

4. **LLM Integration**: Set API key for real AI responses instead of templates

## Troubleshooting

### No clear agent match
Use `verbose` mode to see routing scores for all agents.

### Want different routing behavior
Check `config.py` for customizable parameters:
- Load balancing weight
- Fallback threshold
- Memory history size

### API errors
Make sure your ANTHROPIC_API_KEY is set correctly and has credits.

## Next Steps

1. Read the full [README.md](README.md) for detailed documentation
2. Explore `examples.py` for more advanced usage
3. Modify `agent.py` to customize agent behavior
4. Create custom agents for your specific use case

That's it! You're ready to use Agent Router.
