"""Run a minimal LangChain agent that uses the calculator tool with Groq LLM."""
import os

from calculator_tool.tools import calculator

try:
    from langchain_groq import ChatGroq          # ← changed
    from langchain.agents import initialize_agent, AgentType
    from langchain.tools import Tool
except Exception as e:
    raise RuntimeError("Please install `langchain` and `langchain-groq` packages.") from e


def make_tools():
    try:
        tool = Tool.from_function(calculator, name="calculator",
                                  description="Performs arithmetic calculations. Input: a math expression.")
    except Exception:
        tool = Tool(func=calculator, name="calculator",
                    description="Performs arithmetic calculations. Input: a math expression.")
    return [tool]


def main():
    if not os.environ.get("GROQ_API_KEY"):         # ← changed
        print("ERROR: Please set GROQ_API_KEY in your environment and re-run.")
        return

    llm = ChatGroq(                                # ← changed
        model="llama-3.3-70b-versatile",                    # fast & free on Groq
        temperature=0
    )

    tools = make_tools()
    agent = initialize_agent(tools, llm,
                             agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
                             verbose=True)

    print("Agent ready. Type math questions or 'quit' to exit.")
    while True:
        q = input("> ")
        if not q or q.strip().lower() in ("quit", "exit"):
            break
        try:
            out = agent.run(q)
        except Exception as e:
            out = f"Agent error: {e}"
        print(out)


if __name__ == "__main__":
    main()