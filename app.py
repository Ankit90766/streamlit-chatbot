# import streamlit as st
# from openai_client import send_message

# st.set_page_config(page_title="Chatbot", page_icon="🧠")

# st.title(" Chat Assistant")
# st.caption("A calm, supportive conversation space")

# # Initialize chat history
# if "messages" not in st.session_state:
#     st.session_state.messages = []

# # Display previous messages
# for msg in st.session_state.messages:
#     with st.chat_message(msg["role"]):
#         st.markdown(msg["content"])

# # Chat input
# user_input = st.chat_input("How are you feeling today?")

# if user_input:
#     # Show user message
#     st.session_state.messages.append(
#         {"role": "user", "content": user_input}
#     )
#     with st.chat_message("user"):
#         st.markdown(user_input)

#     # Get assistant response
#     with st.chat_message("assistant"):
#         with st.spinner("Listening..."):
#             reply = send_message(user_input)
#             st.markdown(reply)

#     st.session_state.messages.append(
#         {"role": "assistant", "content": reply}
#     )


import streamlit as st
from openai_client import create_conversation, send_message

st.set_page_config(page_title="Mental Health Assistant", page_icon="🧠")

st.title("🧠 Mental Health Intake Assistant")
st.caption("A calm place to talk")

# Create conversation per user session
if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = create_conversation()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("What’s been on your mind?")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Listening..."):
            reply = send_message(
                st.session_state.conversation_id,
                user_input
            )
            st.markdown(reply)

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )
