from langchain.agents import initialize_agent, Tool
from langchain.llms.fake import FakeListLLM

def search_policy(query):
    return f"Searching policy database for: {query}"

tools = [
    Tool(
        name="PolicySearch",
        func=search_policy,
        description="Search compliance policies."
    )
]

llm = FakeListLLM(
    responses=[
        "Thought: I need to search the policy database\nAction: PolicySearch\nAction Input: AML policy",
        "Thought: I now know the final answer\nFinal Answer: The AML policy requires customer due diligence and transaction monitoring."
    ]
)

agent = initialize_agent(
    tools,
    llm,
    agent="zero-shot-react-description"
)

print(
    agent.run(
        "Find the AML policy."
    )
)
