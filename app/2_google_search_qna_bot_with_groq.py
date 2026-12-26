from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver 

llm = ChatGroq(model="openai/gpt-oss-20b", streaming=True, verbose=True)
search = GoogleSerperAPIWrapper()
in_memory_saver = InMemorySaver()

agent = create_agent(
    model=llm,
    tools=[search.run],
    system_prompt="You are a helpful assistant that can answer questions and perform calculations. You have access to the following tools: Google Search. Use these tools to provide accurate answers to user queries.",
    checkpointer = in_memory_saver
)


while True:
    query = input("user: ")
    
    if(query.lower() in ["exit", "quit"]):
        print("Exiting the chat. Goodbye!")
        break
    
    response = agent.invoke(
        {
            "messages":[
                {
                    "role": "user",
                    "content": query
                }            
            ]
        },
        {
            "configurable":
                {
                    "thread_id": "thread_1"
                }
        }
    )

    print("Assistant:", response["messages"][-1].content)

