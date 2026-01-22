# Agent Router 🚀

[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

> **Intelligent multi-agent routing system** that automatically directs queries to specialized AI agents with confidence scoring, memory, metrics tracking, and Claude API integration.

## The Problem

You have multiple AI agents, each specialized in different domains:
- A **CodeAgent** for programming questions
- A **CreativeAgent** for writing tasks
- An **AnalysisAgent** for explanations

How do you know which agent should handle each query?

## The Solution

**Agent Router** intelligently routes queries to the right agent using:
- 🎯 **Confidence Scoring** - Multi-factor relevance algorithm
- ⚖️ **Load Balancing** - Distributes work fairly across agents
- 📊 **Performance Metrics** - Tracks success rates and usage
- 🧠 **Agent Memory** - Maintains conversation context
- 🔄 **Fallback Logic** - Gracefully handles uncertain matches
- 🤖 **LLM Integration** - Real Claude API responses (optional)

## Features at a Glance

```python
from router import AgentRouter

router = AgentRouter()

# Route a query - agent selection happens automatically
result = router.route("How do I debug Python code?")

print(f"Agent: {result['agent']}")           # CodeAgent
print(f"Confidence: {result['confidence']}")  # 0.36
print(f"Response: {result['response']}")
print(f"Tools Used: {result['tools_used']}")  # ['debugger']
```

### What Happens Under the Hood

1. **Query Analysis** → Calculate relevance for each agent
2. **Load Consideration** → Check agent workload (fair distribution)
3. **Success Bonus** → Prefer agents with high success rates
4. **Final Scoring** → Select best agent
5. **Response Generation** → Agent handles query with full context
6. **Metrics Update** → Track performance for future decisions

## Quick Start ⚡

### Installation

```bash
git clone https://github.com/Ibrahim4594/agent-router.git
cd agent-router
pip install -r requirements.txt
```

### Try It Now

**Demo Mode** (8 sample queries):
```bash
python cli.py demo
```

**Interactive Mode** (chat with the router):
```bash
python cli.py
```

**Run Examples** (8 different use cases):
```bash
python examples.py
```

### Real Output

```
Query: "How do I fix a Python TypeError?"
Selected Agent: CodeAgent
Confidence: 0.18
Tools Used: ['debugger']

Response:
I'll analyze your code query...
For debugging, I recommend:
1. Add print statements
2. Use a debugger
3. Check variable types
4. Review error messages
```

## Architecture 🏗️

### Core Components

```
┌─────────────────────────────────────┐
│       Agent Router                   │
│  (Intelligent Query Router)          │
└─────────────────────────────────────┘
           │
      ┌────┴────┬──────────┬────────────┐
      │          │          │            │
   CodeAgent  Creative   Analysis     Your
    Agent     Agent      Agent      Custom
                                    Agents
```

### Built-in Agents

| Agent | Specializes In | Keywords | Tools |
|-------|---|---|---|
| **CodeAgent** | Programming, debugging, optimization | code, python, debug, error, algorithm | debugger, profiler |
| **CreativeAgent** | Writing, stories, poetry, content | story, poem, write, creative, imagine | content_generator |
| **AnalysisAgent** | Explanations, research, analysis | analyze, explain, what, how, why | research |

## Advanced Features

### Agent Memory

Each agent remembers the conversation:

```python
agent = CodeAgent()

# Add to conversation history
agent.memory.add_message("user", "What is a decorator?")
agent.memory.add_message("assistant", "Decorators are...")

# Store contextual facts
agent.memory.set_fact("user_skill_level", "intermediate")

# Get conversation context
context = agent.memory.get_context()
```

### Performance Metrics

Track how agents perform:

```python
router = AgentRouter()
# ... route some queries ...

# Get statistics
stats = router.get_agent_stats()
for stat in stats:
    print(f"{stat['agent']}: {stat['success_rate']} success rate")

# View routing history
history = router.get_routing_history(limit=10)
```

### Custom Agents

Create specialized agents in 10 lines:

```python
from agent import Agent
from router import AgentRouter

class MathAgent(Agent):
    def __init__(self):
        super().__init__(
            "MathAgent",
            "Handles mathematical questions",
            ["math", "calculate", "equation", "solve"]
        )

    def handle(self, query):
        confidence = self.calculate_relevance_score(query)
        response = f"Solving: {query}"

        self.memory.add_message("user", query)
        self.memory.add_message("assistant", response)
        self.update_metrics(confidence, ["calculator"])

        return {
            'response': response,
            'confidence': confidence,
            'tools_used': ["calculator"],
            'reasoning': "Mathematical problem-solving applied"
        }

router = AgentRouter()
router.add_agent(MathAgent())
```

### Routing Algorithm

The router uses a **multi-factor scoring system**:

```
Final Score = Relevance × Load Factor × Success Bonus

- Relevance (0-1)        : Keyword matching strength
- Load Factor (0.8-1.0)  : Inverse of agent workload
- Success Bonus (1.0-1.1): Based on past performance
```

### Fallback Routing

Automatically try a second agent if confidence is low:

```python
result = router.route_with_fallback("Quantum computing")

if result['fallback_used']:
    print("Switched to second-best agent")
```

## CLI Modes

### Interactive Mode
```bash
python cli.py
```

Commands:
- Type any query to route it
- `stats` - Show agent performance
- `history` - View recent routing
- `verbose` - See detailed scoring
- `clear` - Clear LLM memory
- `q` - Quit

### Demo Mode
```bash
python cli.py demo
```

Runs 8 sample queries and shows final statistics.

### LLM Mode (with Claude API)
```bash
export ANTHROPIC_API_KEY='sk-...'
python cli.py llm
```

Gets real AI responses from Claude instead of templates.

## Configuration

Customize behavior in `config.py`:

```python
RouterConfig(
    enable_load_balancing=True,
    enable_fallback=True,
    fallback_confidence_threshold=0.3,
    agent_memory_max_history=10,
    llm_model="claude-3-5-sonnet-20241022",
    llm_max_tokens=500
)
```

## Project Structure

```
agent-router/
├── agent.py              # Core agent classes
├── router.py             # Intelligent router
├── llm_integration.py    # Claude API integration
├── cli.py                # Interactive interface
├── config.py             # Configuration
├── examples.py           # Usage examples
├── requirements.txt      # Dependencies
├── README.md             # This file
├── QUICKSTART.md         # Quick start guide
└── .gitignore            # Git ignore rules
```

## File Breakdown

| File | Lines | Purpose |
|------|-------|---------|
| `agent.py` | 270 | Agent base class, memory, metrics |
| `router.py` | 142 | Intelligent routing with scoring |
| `llm_integration.py` | 92 | Claude API integration |
| `cli.py` | 145 | Interactive CLI interface |
| `config.py` | 56 | Configuration management |
| `examples.py` | 206 | 8 complete examples |
| **Total** | **912** | **Full framework** |

## Use Cases

1. **Customer Support** - Route technical vs. creative vs. general questions
2. **Educational Platforms** - Match students with specialized tutors
3. **Content Generation** - Distribute work across expert agents
4. **Multi-domain Chatbots** - Intelligent question routing
5. **API Backends** - Smart request dispatcher
6. **AI Testing** - Compare agent responses on routing accuracy

## Examples

See `examples.py` for 8 real-world scenarios:

1. ✅ Basic query routing
2. ✅ Multiple queries with statistics
3. ✅ Agent memory and context
4. ✅ Custom agent creation
5. ✅ Load balancing visualization
6. ✅ Fallback routing
7. ✅ Routing history analysis
8. ✅ Configuration management

Run them all:
```bash
python examples.py
```

## How Routing Works

### Step 1: Score All Agents
```
CodeAgent:     Relevance=0.36, Load=0.95, Success=1.10 → Score=0.377
CreativeAgent: Relevance=0.00, Load=0.80, Success=1.05 → Score=0.000
AnalysisAgent: Relevance=0.11, Load=1.00, Success=1.08 → Score=0.119
```

### Step 2: Select Best
```
Winner: CodeAgent (highest score)
```

### Step 3: Get Response
```
CodeAgent processes query with full memory and context
```

### Step 4: Update Metrics
```
CodeAgent stats updated for next routing decision
```

## Performance Metrics

View agent performance:

```
--- Agent Statistics ---

CodeAgent:
  Total Queries: 42
  Success Rate: 95.2%
  Avg Confidence: 0.68
  Tools Used: {'debugger': 23, 'profiler': 8}

CreativeAgent:
  Total Queries: 28
  Success Rate: 98.1%
  Avg Confidence: 0.71
  Tools Used: {'content_generator': 28}

AnalysisAgent:
  Total Queries: 35
  Success Rate: 91.4%
  Avg Confidence: 0.62
  Tools Used: {'research': 35}
```

## Scoring Factors Deep Dive

### Relevance Scoring
Agents match keywords in your query:
- "Python code" → CodeAgent matches "code"
- "Write poem" → CreativeAgent matches "write" and "poem"
- "Explain AI" → AnalysisAgent matches "explain"

### Load Balancing
If CodeAgent has handled 80% of queries, other agents get a boost:
- Prevents one agent from becoming a bottleneck
- Ensures fair distribution of work
- Configurable impact (default: 20%)

### Success Bonus
Agents with higher success rates get preference:
- CodeAgent at 95% success gets 1.10x multiplier
- CreativeAgent at 80% success gets 1.08x multiplier
- Encourages picking reliable agents

## Installation & Setup

### Requirements
- Python 3.8+
- pip

### Steps

```bash
# Clone the repo
git clone https://github.com/Ibrahim4594/agent-router.git
cd agent-router

# Install dependencies
pip install -r requirements.txt

# Optional: Set Claude API key
export ANTHROPIC_API_KEY='sk-...'

# Run demo
python cli.py demo
```

## API Reference

### AgentRouter

```python
router = AgentRouter()

# Route a single query
result = router.route(query: str) -> dict

# Route with fallback
result = router.route_with_fallback(query: str) -> dict

# Get statistics
stats = router.get_agent_stats() -> list[dict]

# Get history
history = router.get_routing_history(limit=10) -> list[dict]

# Add custom agent
router.add_agent(agent: Agent)

# Print stats
router.print_stats()
```

### Agent Base Class

```python
agent = CodeAgent()

# Get relevance score
score = agent.calculate_relevance_score(query: str) -> float

# Handle query
result = agent.handle(query: str) -> dict

# Update metrics
agent.update_metrics(confidence: float, tools_used: list)

# Access memory
agent.memory.add_message(role: str, content: str)
agent.memory.get_context() -> str
agent.memory.set_fact(key: str, value: any)
agent.memory.get_fact(key: str) -> any
```

## Configuration

All settings in `config.py`:

```python
RouterConfig(
    enable_load_balancing: bool = True
    load_balance_weight: float = 0.2
    enable_fallback: bool = True
    fallback_confidence_threshold: float = 0.3
    agent_memory_max_history: int = 10
    routing_history_max_size: int = 100
    llm_model: str = "claude-3-5-sonnet-20241022"
    llm_max_tokens: int = 500
)
```

## Contributing

Pull requests welcome! Areas for contribution:

- [ ] Vector embeddings for semantic routing
- [ ] Dynamic agent creation
- [ ] Cost tracking per agent
- [ ] A/B testing routing strategies
- [ ] Agent collaboration workflows
- [ ] Web UI for visualization
- [ ] Logging and monitoring
- [ ] Additional agent types

## License

MIT License - See LICENSE file for details

## Author

**Ibrahim** - [GitHub](https://github.com/Ibrahim4594)

## Changelog

### v1.0.0 (Initial Release)
- ✅ Core agent router system
- ✅ 3 built-in agents (Code, Creative, Analysis)
- ✅ Confidence scoring with load balancing
- ✅ Agent memory and metrics
- ✅ CLI interface with demo mode
- ✅ Claude API integration
- ✅ Comprehensive examples
- ✅ Full documentation

## Support

Have questions? Issues?
- Open an issue on [GitHub](https://github.com/Ibrahim4594/agent-router/issues)
- Check [QUICKSTART.md](QUICKSTART.md) for quick start
- See `examples.py` for usage patterns

## Roadmap

- [ ] Web dashboard for routing visualization
- [ ] Webhook support for integration
- [ ] Agent communication for complex tasks
- [ ] Cost estimation per route
- [ ] Performance benchmarking
- [ ] Docker containerization
- [ ] REST API wrapper

---

**Made with ❤️ for intelligent AI agent orchestration**
