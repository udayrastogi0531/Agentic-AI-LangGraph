import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage

# Page setup for premium feel
st.set_page_config(
    page_title="LangGraph Chatbot",
    page_icon="🤖",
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

st.title("🤖 LangGraph Chatbot")
st.markdown("<p class='subtitle'>A conversational interface powered by LangGraph, Groq, and Llama 3.3.</p>", unsafe_allow_html=True)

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

    with st.spinner("Thinking..."):
        try:
            response = chatbot.invoke({'messages': [HumanMessage(content=user_input)]}, config=CONFIG)
            ai_message = response['messages'][-1].content
        except Exception as e:
            ai_message = f"Error: {e}"

    # first add the message to message_history
    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})
    with st.chat_message('assistant'):
        st.markdown(ai_message)