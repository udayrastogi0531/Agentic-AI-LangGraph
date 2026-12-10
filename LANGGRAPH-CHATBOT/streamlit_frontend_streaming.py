import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage

# Page setup for premium feel
st.set_page_config(
    page_title="LangGraph Streaming Chatbot",
    page_icon="⚡",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom premium styling
st.markdown("""
<style>
    /* Styling headers & buttons */
    h1 {
        font-family: 'Inter', sans-serif;
        background: linear-gradient(90deg, #3b82f6, #8b5cf6, #ec4899);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        letter-spacing: -0.5px;
    }
    .subtitle {
        color: #6b7280;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

st.title("⚡ LangGraph Streaming Chatbot")
st.markdown("<p class='subtitle'>A real-time streaming conversational interface powered by LangGraph, Groq, and Llama 3.3.</p>", unsafe_allow_html=True)

# st.session_state -> dict -> 
CONFIG = {'configurable': {'thread_id': 'thread-1'}}

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

# loading the conversation history
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.markdown(message['content'])

user_input = st.chat_input('Type your message here...')

if user_input:

    # first add the message to message_history
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.markdown(user_input)

    # first add the message to message_history
    with st.chat_message('assistant'):
        try:
            ai_message = st.write_stream(
                message_chunk.content for message_chunk, metadata in chatbot.stream(
                    {'messages': [HumanMessage(content=user_input)]},
                    config= {'configurable': {'thread_id': 'thread-1'}},
                    stream_mode= 'messages'
                )
            )
        except Exception as e:
            ai_message = f"Error: {e}"
            st.error(ai_message)

    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})
