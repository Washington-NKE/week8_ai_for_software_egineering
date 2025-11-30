# Section 1: Short Answer Questions

## 1. Compare and contrast LangChain and AutoGen
- **LangChain**: An orchestration framework that chains LLM operations, connects to external data (RAG), and maintains simple memory across interactions. Best for linear, predictable applications (chatbots, document summarizers). Limitations: complexity and debugging difficulty as chains grow; centralized controller logic.
- **AutoGen (Microsoft)**: Focuses on multi-agent collaboration where specialized agents (e.g., "Coder", "Reviewer") converse to solve tasks. Suited for iterative workflows, complex problem-solving, and code generation. Limitations: higher token costs and non-deterministic agent interactions that are harder to control and predict.

## 2. How AI agents are transforming supply chain management
AI agents shift supply chains from reactive to predictive and autonomous operations. Examples:
- Demand Forecasting Agents use social media and weather data to adjust orders proactively.
- Route Optimization Agents dynamically reroute shipments based on live traffic.
- Business impact: reduced inventory waste, faster deliveries, improved resilience (e.g., Walmart using agents to speed procurement negotiations).

## 3. Describe "Human-Agent Symbiosis" and the future of work
Human-Agent Symbiosis is a partnership where agents handle data-heavy or repetitive tasks while humans handle strategy, ethics, and edge cases. The model includes a feedback loop—agents learn from human corrections and humans use agent insights. Future work shifts from manual execution to oversight and decision-making (e.g., analysts interpreting agent-generated risk assessments).

## 4. Ethical implications of autonomous AI agents in financial decision-making
Key risks:
- Bias: Agents trained on historical data can perpetuate systemic bias (e.g., discriminatory loan denials).
- Accountability: Black-box decisions create legal and liability uncertainty (e.g., flash crashes).
Mitigations:
- Explainable AI (XAI) that logs human-readable reasoning.
- Human-in-the-loop (HITL) triggers for high-stakes decisions.
- Circuit breakers to shut down agents when risk thresholds are exceeded.

## 5. Challenges of memory and state management in AI agents
Challenges:
- LLMs are stateless; maintaining context across multi-step workflows is hard.
- Context window limits and cost constraints restrict how much can be remembered.
- Hallucination: agents may fabricate "memories" to fill gaps.
Solutions:
- Use vector databases (e.g., Pinecone) for long-term memory storage and retrieval of relevant context.
- Design robust state-management patterns to avoid loops, forgotten instructions, and workflow failures.