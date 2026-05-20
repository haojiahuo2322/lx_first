from fastapi import FastAPI
from graph import run_agent_flow

app = FastAPI()

@app.post("/alert")
async def handle_alert(alert: dict):
    result = await run_agent_flow(alert)
    return {"result": result}
