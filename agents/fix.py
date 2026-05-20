from langchain.chat_models import ChatOpenAI
from tools.shell_tool import execute_fix

llm = ChatOpenAI(model="gpt-4o-mini")

async def fix_agent(state):
    analysis = state["analysis"]

    prompt = f"""
根据根因分析：
{analysis}

给出自动修复步骤（shell命令）
"""

    fix_plan = await llm.apredict(prompt)

    execution_result = execute_fix(fix_plan)

    state["fix_plan"] = fix_plan
    state["execution"] = execution_result

    return state
