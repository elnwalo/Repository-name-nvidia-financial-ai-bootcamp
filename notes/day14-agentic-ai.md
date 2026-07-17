1. What is an AI Agent?
 An AI agent is a system that uses an LLM or another model as a reasoning component and can plan, use tools, maintain state, and perform multi-step actions toward a goal within defined permissions and guardrails. It doesn't just respond; it plans and acts.
2. How is an AI Agent different from an LLM?
 An LLM generates outputs from the prompt and context it receives. An agent adds state, tools, orchestration, and an iterative control loop that allows the system to pursue a goal and respond to intermediate results.
3. What are the four pillars of an AI Agent?
 1.Reasoning and planning
2.Tool use and action
3.Memory and state
4.Observation and reflection
Execution is important, but the defining agent loop is:
Plan → Act → Observe → Adapt


4. Why are tools important?
 Tools are what let an agent go beyond "just talking”,  they connect the LLM's reasoning to the real world: searching a database, calling an API, running code, checking a policy document. Without tools, an agent can only generate plausible-sounding text; with tools, it can retrieve real, current, verifiable information and take real actions.
Tool results can be verifiable, but the agent’s interpretation of them must still be validated.
Tools reduce hallucination risk; they do not eliminate it.
5. What role does memory play?
 Memory lets an agent maintain context across multiple steps or interactions, remembering what it already tried, what it learned, or what the user said earlier rather than treating every step as an isolated, stateless call. This is critical for multi-step tasks (you need to remember step 1's result to inform step 3) and for personalization across sessions.
Working memory: current task state
Episodic memory: prior interactions or completed tasks
Semantic memory: stored facts and organizational knowledge
Memory should be governed carefully because persistent memory can introduce privacy, retention, and stale-data risks.
6. What is reflection?
 Reflection is when an agent evaluates its own output or reasoning before finalizing an answer, essentially self-critiquing. Instead of just generating a response and stopping, a reflective agent might ask itself "did that actually answer the question correctly?" or "was that tool call necessary?" and revise its approach if not. It's a technique used to improve accuracy and catch mistakes without human intervention.
Correct. Reflection is better described as evaluating results and deciding whether to revise, retry, or escalate.
Avoid implying that the agent exposes or inspects a reliable hidden reasoning trace. In practice, it may evaluate:
Whether the tool result satisfies the goal
Whether evidence is sufficient
Whether constraints were followed
Whether human review is needed
7. What is MCP?
 MCP is an open protocol originally introduced by Anthropic that standardizes how AI applications discover and interact with tools, resources, and prompts exposed by external systems.
MCP provides the connectivity contract. It does not by itself solve identity, authorization, approval workflows, data governance, or tool safety.
8. What are Multi-Agent Systems?
 Instead of one agent handling an entire task alone, a multi-agent system splits work across multiple specialized agents, each handling a sub-task, coordinating with each other toward a shared goal. For example: one agent might research a topic, another might draft content, and a third might review it, similar to how a human team divides labor rather than one person doing everything.
More agents do not automatically produce a better system.
Multi-agent architectures introduce coordination overhead, duplicated work, latency, conflicting outputs, and harder observability. Use multiple agents when specialization or organizational separation genuinely helps.
9. How would a bank use AI agents?
 Several practical applications:
Compliance/AML monitoring: agents that search policy databases and flag suspicious transactions (very close to what your PolicySearch script demonstrated)
Customer service: agents that check account details, answer questions, and even execute simple actions like transfers or dispute filing
Fraud detection: agents that investigate flagged transactions by pulling data from multiple systems and reasoning about risk
Loan/credit processing: agents that gather documents, verify information, and pre-screen applications before human review
Internal operations: agents that help employees search internal policy docs, generate reports, or automate repetitive compliance checks
For transfers, disputes, loan decisions, or regulatory filings, the agent should not automatically execute consequential actions without authorization controls.
A safer architecture is:
Agent investigates and recommends → deterministic policies validate → authorized human or system approves → action is executed → complete audit record is retained.
Also consider adding:
Trade surveillance
Know Your Customer document processing
Regulatory change analysis
Financial-crime case summarization
Research and wealth-management assistants



