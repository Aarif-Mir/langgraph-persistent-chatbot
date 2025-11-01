from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph.message import add_messages
from dotenv import load_dotenv
import sqlite3

load_dotenv()
import os

from langchain_groq import ChatGroq
groq_api_key=os.getenv("GROQ_API_KEY")
llm = ChatGroq(groq_api_key=groq_api_key,model_name="llama-3.1-8b-instant")

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

def chat_node(state: ChatState):
    messages = state['messages']
    response = llm.invoke(messages)
    return {"messages": [response]}

conn = sqlite3.connect(database='chatbot.db', check_same_thread=False)  #  check_same_thread=False to avoid threading issues , as by default it runs only on the thread it was created. 

# Checkpointer
checkpointer = SqliteSaver(conn=conn)

graph = StateGraph(ChatState)
graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)

chatbot = graph.compile(checkpointer=checkpointer)

def retrieve_all_threads():
    all_threads = set()
    for checkpoint in checkpointer.list(None):   # passing None to get all checkpoints , we can also pass a specific thread_id to get checkpoints of that thread only
        all_threads.add(checkpoint.config['configurable']['thread_id'])

    return list(all_threads)



def thread_name_with_id():
    thread_data = set()
    for checkpoint in checkpointer.list(None):
        thread_data.add( (checkpoint.config['configurable']['thread_id'], checkpoint.metadata['thread_name']) ) 
    return thread_data




# #Test   # for thread_name metadata
# state = {}
# state["thread_name"] = {"123": "Test Thread1","658": "Test Thread2","546": "Test Thread3"}
# CONFIG = {
#         "configurable": {"thread_id":"123" },
#         "metadata": {
#             "thread_id": "123",
#             "thread_name": state["thread_name"].get("123", str("123")),  
#         },
#         "run_name": "chat_turn",
#     }

# chatbot.invoke( {'messages': [HumanMessage(content= "What are the latest advancements in GenAI?")]},
#                 config= CONFIG,)

# # Also i need to get the thread_id associated with thread_name (metadata)
# thread_data = set()
# for checkpoint in checkpointer.list(None):
#     thread_data.add( (checkpoint.config['configurable']['thread_id'], checkpoint.metadata['thread_name']) ) 
# print("Thread Data in DB: ", list(thread_data))




