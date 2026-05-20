from langchain.chat_models import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

async def diagnosis_agent(state):
    alert = state["alert"]

    prompt = f"""
你是SRE诊断专家，请分析以下告警：
{alert}

输出：
- 可能的异常组件
- 需要查看的日志类型
"""

    result = await llm.apredict(prompt)

    state["diagnosis"] = result
    return state
