import streamlit as st
from langgraph_database_backand import chatbot, retrieve_all_threads,thread_name_with_id
from langchain_core.messages import HumanMessage
import uuid
# from langsmith import 
import os
from dotenv import load_dotenv
load_dotenv()

# **************************************** utility functions *************************

def generate_thread_id():
    thread_id = uuid.uuid4()
    return thread_id

def reset_chat():
    thread_id = generate_thread_id()
    st.session_state['thread_id'] = thread_id
    add_thread(st.session_state['thread_id'])
    st.session_state['message_history'] = []

def add_thread(thread_id):
    if thread_id not in st.session_state['chat_threads']:
        st.session_state['chat_threads'].append(thread_id)

def load_conversation(thread_id):
    state = chatbot.get_state(config={'configurable': {'thread_id': thread_id}})
    # Check if messages key exists in state values, return empty list if not
    return state.values.get('messages', [])

def add_thread_name(thread_id, user_input):
    if thread_id not in st.session_state['thread_name']: 
        import os
        from dotenv import load_dotenv
        load_dotenv()
        from langchain_groq import ChatGroq
        groq_api_key=os.getenv("GROQ_API_KEY")
        llm = ChatGroq(groq_api_key=groq_api_key,model_name="llama-3.1-8b-instant")
        prompt = (
            f"Generate a concise, specific, and meaningful title (maximum 5 words) "
            f"that best represents the main topic or intent of this chat conversation. "
            f"Return only the title text, without punctuation, quotes, or extra words. "
            f"Input: {user_input}"
            )
        response = llm.invoke([HumanMessage(content=prompt)])
        title = response.content.strip()
        st.session_state['thread_name'][thread_id] = title


# **************************************** Session Setup ******************************
if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()

if 'chat_threads' not in st.session_state:
    st.session_state['chat_threads'] = retrieve_all_threads()

if 'thread_name' not in st.session_state:
     st.session_state['thread_name'] = {}
     for tup in  thread_name_with_id():
        st.session_state['thread_name'][tup[0]] = tup[1]

add_thread(st.session_state['thread_id'])


# **************************************** Sidebar UI *********************************

st.sidebar.title('LangGraph Chatbot')

if st.sidebar.button('New Chat'):
    reset_chat()

st.sidebar.header('My Conversations')

for thread_id in st.session_state['chat_threads'][::-1]:
    if st.sidebar.button(st.session_state['thread_name'].get(thread_id, str(thread_id))):
        st.session_state['thread_id'] = thread_id
        messages = load_conversation(thread_id)

        temp_messages = []

        for msg in messages:
            if isinstance(msg, HumanMessage):
                role='user'
            else:
                role='assistant'
            temp_messages.append({'role': role, 'content': msg.content})

        st.session_state['message_history'] = temp_messages


# **************************************** Main UI ************************************

# loading the conversation history
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])

user_input = st.chat_input('Type here')

if user_input:
    add_thread_name(st.session_state['thread_id'], user_input)
    # first add the message to message_history
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.text(user_input)

    #CONFIG = {'configurable': {'thread_id': st.session_state['thread_id']}}

    CONFIG = {
    "configurable": {"thread_id": st.session_state["thread_id"]},
    "metadata": {
        "thread_id": st.session_state["thread_id"],
        "thread_name": st.session_state["thread_name"].get(
            st.session_state["thread_id"], 
            str(st.session_state["thread_id"])
        ),
    },
    "run_name": "chat_turn",
}


    # first add the message to message_history
    with st.chat_message('assistant'):

        ai_message = st.write_stream(
            message_chunk.content for message_chunk, metadata in chatbot.stream(
                {'messages': [HumanMessage(content=user_input)]},
                config= CONFIG,
                stream_mode= 'messages'
            )
        )

    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})
    st.rerun()

