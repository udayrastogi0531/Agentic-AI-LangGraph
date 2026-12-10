import os
from pathlib import Path
from typing import Annotated, TypedDict

from dotenv import load_dotenv
from langchain_core.messages import BaseMessage
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages

# Load .env
for env_name in (".env", "..env"):
    env_path = Path(__file__).with_name(env_name)
    if env_path.exists():
        load_dotenv(env_path, override=False)


class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


def _get_llm() -> ChatGroq:
    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError(
            "GROQ_API_KEY is not set. Add it to .env or ..env before starting the chatbot."
        )
 
    return ChatGroq(
        model="llama-3.3-70b-versatile",  # or another Groq-supported model
        temperature=0
    )


def chat_node(state: ChatState):
    messages = state["messages"]
    response = _get_llm().invoke(messages)
    return {"messages": [response]}


# Checkpointer
checkpointer = InMemorySaver()

graph = StateGraph(ChatState)
graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)

chatbot = graph.compile(checkpointer=checkpointer)

# for message_chunk, metadata in chatbot.stream(
#     {'messages': [HumanMessage(content='what is AI')]},
#     config= {'configurable': {'thread_id': 'thread-1'}},
#     stream_mode = "messages"

# ):
#     if message_chunk.content:
#         print(message_chunk.content,end="",flush=True)


# print(type(stream))
# class generator hoga okk n
# COnFIG ={'configurable':{'thread_id':'thread-1'}}
# chatbot.invoke(
#                 {"messages": [HumanMessage(content='Hi My name is Uday')]},
#                 config=CONFIG,
#                 stream_mode="messages"
#             )

# print (chatbot.get_state(config=CONFIG).values['messages'])