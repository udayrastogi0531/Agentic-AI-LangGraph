import streamlit as st
from langgraph_database_backend import chatbot, retrieve_all_threads
from langchain_core.messages import HumanMessage, AIMessage
import uuid

# Page setup for premium feel
st.set_page_config(
    page_title="LangGraph DB Chatbot",
    page_icon="💾",
    layout="wide",
    initial_sidebar_state="expanded"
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
        margin-bottom: 5px !important;
    }
    .subtitle {
        color: #888888;
        font-size: 1.05rem;
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# **************************************** utility functions *************************

def generate_thread_id():
    return str(uuid.uuid4())

def reset_chat():
    thread_id = generate_thread_id()
    st.session_state['thread_id'] = thread_id
    add_thread(st.session_state['thread_id'], "New Chat")
    st.session_state['message_history'] = []

def add_thread(thread_id, title="New Chat"):
    if 'chat_threads' not in st.session_state:
        st.session_state['chat_threads'] = []
    if thread_id not in st.session_state['chat_threads']:
        st.session_state['chat_threads'].append(thread_id)
    if 'thread_titles' not in st.session_state:
        st.session_state['thread_titles'] = {}
    if thread_id not in st.session_state['thread_titles']:
        st.session_state['thread_titles'][thread_id] = title

def load_conversation(thread_id):
    state = chatbot.get_state(config={'configurable': {'thread_id': thread_id}})
    return state.values.get('messages', [])

def get_thread_title(thread_id):
    if 'thread_titles' not in st.session_state:
        st.session_state['thread_titles'] = {}
    
    if thread_id in st.session_state['thread_titles'] and st.session_state['thread_titles'][thread_id] != "New Chat":
        return st.session_state['thread_titles'][thread_id]
    
    try:
        messages = load_conversation(thread_id)
        for msg in messages:
            if isinstance(msg, HumanMessage) and msg.content:
                title = msg.content[:30] + "..." if len(msg.content) > 30 else msg.content
                st.session_state['thread_titles'][thread_id] = title
                return title
    except Exception:
        pass
        
    return st.session_state['thread_titles'].get(thread_id, "New Chat")


# **************************************** Session Setup ******************************
if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()

if 'chat_threads' not in st.session_state:
    st.session_state['chat_threads'] = retrieve_all_threads()

if 'thread_titles' not in st.session_state:
    st.session_state['thread_titles'] = {}

add_thread(st.session_state['thread_id'])


# **************************************** Sidebar UI *********************************

st.sidebar.title('💬 Database Threads')

if st.sidebar.button('➕ New Chat', use_container_width=True):
    reset_chat()
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.subheader('History')

for thread_id in st.session_state['chat_threads'][::-1]:
    is_active = (thread_id == st.session_state['thread_id'])
    title = get_thread_title(thread_id)
    
    label = f"💬 {title}"
    if is_active:
        label = f"👉 {title} (Active)"
        
    if st.sidebar.button(label, key=f"btn_{thread_id}", use_container_width=True):
        st.session_state['thread_id'] = thread_id
        messages = load_conversation(thread_id)

        temp_messages = []
        for msg in messages:
            if isinstance(msg, HumanMessage):
                role = 'user'
            else:
                role = 'assistant'
            if msg.content:
                temp_messages.append({'role': role, 'content': msg.content})

        st.session_state['message_history'] = temp_messages
        st.rerun()

st.sidebar.markdown("---")
st.sidebar.caption(f"Active Thread ID:\n`{st.session_state['thread_id']}`")


# **************************************** Main UI ************************************

active_title = get_thread_title(st.session_state['thread_id'])
st.title("💾 LangGraph DB Chatbot")
st.markdown(f"<p class='subtitle'>Conversation: <b>{active_title}</b></p>", unsafe_allow_html=True)

# loading the conversation history
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.markdown(message['content'])

user_input = st.chat_input('Type your message here...')

if user_input:
    if not st.session_state['message_history']:
        title = user_input[:30] + "..." if len(user_input) > 30 else user_input
        st.session_state['thread_titles'][st.session_state['thread_id']] = title

    # first add the message to message_history
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.markdown(user_input)

    CONFIG = {
        "configurable": {"thread_id": st.session_state["thread_id"]},
        "metadata": {
            "thread_id": st.session_state["thread_id"]
        },
        "run_name": "chat_turn",
    }

    with st.chat_message("assistant"):
        def ai_only_stream():
            try:
                for message_chunk, metadata in chatbot.stream(
                    {"messages": [HumanMessage(content=user_input)]},
                    config=CONFIG,
                    stream_mode="messages"
                ):
                    if isinstance(message_chunk, AIMessage) and message_chunk.content:
                        yield message_chunk.content
            except Exception as e:
                yield f"Error: {e}"

        ai_message = st.write_stream(ai_only_stream())

    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})
    st.rerun()