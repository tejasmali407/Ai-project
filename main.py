from fastapi import FastAPI
from pydantic import BaseModel
from langchain_core.messages import HumanMessage
from agent import agent_app

app = FastAPI(title="Agentic AI Question-Answer Helper")

class RequestModel(BaseModel):
    message: str
    thread_id: str = "1"

from fastapi.responses import HTMLResponse

@app.get("/", response_class=HTMLResponse)
def read_root():
    with open("index.html", "r") as f:
        return f.read()

@app.get("/chat")
def chat_info():
    return {"message": "This endpoint requires a POST request with a JSON body: {'message': 'your query', 'thread_id': '1'}"}

@app.post("/chat")
async def chat_endpoint(req: RequestModel):
    config = {"configurable": {"thread_id": req.thread_id}}
    
    # Stream the graph execution
    # stream_mode="values" returns the full state at each step.
    # We want the final response.
    final_response = None
    
    # We pass the user message. The system message is handled in the chatbot node or prepended there.
    # In agent.py, I prepended sys_msg in the chatbot node.
    # So here we just pass the human message.
    
    inputs = {"messages": [HumanMessage(content=req.message)]}
    
    try:
        for event in agent_app.stream(inputs, config, stream_mode="values"):
            final_response = event["messages"][-1]
        return {"response": final_response.content}
    except Exception as e:
        return {"response": f"Error: {str(e)}"}
