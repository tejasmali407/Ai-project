import os
from typing import TypedDict, Annotated, List
from dotenv import load_dotenv

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, AnyMessage
from langchain_core.prompts import ChatPromptTemplate

from tools import lookup_info, lookup_info_model

# Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY is not set. Please add it to the .env file.")

# Define AgentState
class AgentState(TypedDict):
    messages: List[AnyMessage]

# Initialize LLM
# Using llama-3.1-8b-instant which supports tool calling and is currently available
# Other supported models you can try: llama-3.3-70b-versatile, mixtral-8x7b-32768, gemma2-9b-it
llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0, api_key=api_key)

# Bind tools - Use Pydantic model for Groq API (it expects BaseModel, not StructuredTool)
# But keep StructuredTool for ToolNode execution
tools_for_groq = [lookup_info_model]  # Pydantic model for Groq
tools_for_execution = [lookup_info]   # StructuredTool for ToolNode
llm_with_tools = llm.bind_tools(tools_for_groq)

# System Message
sys_msg = SystemMessage(content="You are a helpful university assistant. You MUST use the lookup_info tool if the user asks about: exams, library, registrar, tuition, admission, cafeteria, parking, student ID, gym, wifi, or any other university-related information. For general questions or conversations, answer directly without using the tool.")

# Define Nodes
def chatbot(state: AgentState):
    return {"messages": [llm_with_tools.invoke([sys_msg] + state["messages"])]}

# Graph Construction
builder = StateGraph(AgentState)

builder.add_node("chatbot", chatbot)
builder.add_node("tools", ToolNode(tools_for_execution))

builder.add_edge(START, "chatbot")
builder.add_conditional_edges(
    "chatbot",
    tools_condition,
)
builder.add_edge("tools", "chatbot")

# Memory
memory = MemorySaver()
agent_app = builder.compile(checkpointer=memory)
