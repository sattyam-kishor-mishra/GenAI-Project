from dotenv import load_dotenv
load_dotenv()

# from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_groq import ChatGroq

from streamlit import streamlit as st

# llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash")

llm = ChatGroq(model="openai/gpt-oss-20b", streaming=True, verbose=True)

st.title("🤖AskBuddy -AI QNA Bot")
st.markdown("AskBuddy is an AI-powered Q&A bot that can answer your questions using the Gemini-3.8-flash model from Google Generative AI. Type your question below and get instant answers!")

if "messages" not in st.session_state:
    st.session_state.messages = []
    

    
# st.session_state.messages = st.session_state.get("messages", [])

for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).write(content)


query = st.chat_input("Type your question here...")

if(query):
    st.session_state.messages.append({"role": "user", "content": query})
    st.chat_message("user").write(query)
    with st.spinner("⏳ Thinking..."):
        response = llm.stream(st.session_state.messages)
    for chunk in response:
        st.chat_message("ai").write(chunk.content)
    st.session_state.messages.append({"role": "ai", "content": chunk.content})

# while True:
#     query = input("You: ")
    
#     if query.lower() in ["exit", "quit"]:
#         print("Exiting the chat. Goodbye!")
#         break
    
#     res = llm.invoke(query)

#     print(res.text, "\n")