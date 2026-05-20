from langgraph.graph import StateGraph
from agents.diagnosis import diagnosis_agent
from agents.analysis import analysis_agent
from agents.fix import fix_agent

class State(dict):
    pass

async def run_agent_flow(alert):
    state = State()
    state["alert"] = alert

    graph = StateGraph(State)

    graph.add_node("diagnosis", diagnosis_agent)
    graph.add_node("analysis", analysis_agent)
    graph.add_node("fix", fix_agent)

    graph.set_entry_point("diagnosis")

    graph.add_edge("diagnosis", "analysis")
    graph.add_edge("analysis", "fix")

    app = graph.compile()

    result = await app.ainvoke(state)
    return result
