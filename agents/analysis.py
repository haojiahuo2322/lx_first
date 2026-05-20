from langchain.chat_models import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

async def analysis_agent(state):
    diagnosis = state["diagnosis"]

    prompt = f"""
根据诊断信息：
{diagnosis}

请进行根因分析：
- 根因是什么？
- 影响范围
"""

    result = await llm.apredict(prompt)

    state["analysis"] = result
    return state
