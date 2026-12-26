from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from streamlit import streamlit as st

load_dotenv()

st.title("🤖AskBuddy -AI QNA Bot")
st.markdown("AskBuddy is an AI-powered Q&A bot that can answer your questions using the Gemini-3.8-flash model from Google Generative AI. Type your question below and get instant answers!")

llm = ChatGroq(model="openai/gpt-oss-20b", streaming=True, verbose=True)
search = GoogleSerperAPIWrapper()
agent_tools = [search.run]

if "in_memory_saver" not in st.session_state:
    st.session_state.in_memory_saver = InMemorySaver()
    st.session_state.history = []


for message in st.session_state.history:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).write(content)



agent = create_agent(
    model=llm,
    tools=agent_tools,
    system_prompt="You are a helpful assistant that can answer questions and perform calculations. You have access to the following tools: Google Search. Use these tools to provide accurate answers to user queries.",
    checkpointer=st.session_state.in_memory_saver
)


query = st.chat_input("Type your question here...")

if(query):
    st.session_state.history.append({"role": "user", "content": query})
    st.chat_message("user").write(query)
    with st.spinner("⏳ Thinking..."):
        response = agent.stream(
            {"messages":[{"role": "user", "content": query }]},
            {"configurable":{"thread_id": "thread_1"}},
            stream_mode="messages"
        )
    # answer = response["messages"][-1].content
    # st.chat_message("ai").write(answer)
    # st.session_state.history.append({"role": "ai", "content": answer})
    
    ai_container = st.chat_message("ai")
    with ai_container:
        space = st.empty()
        
        message = ""
        
        for chunk in response:
            # print(chunk[0].content)            
            message = message + chunk[0].content            
            space.write(message)
            
        st.session_state.history.append({"role": "ai", "content": message})