from dotenv import load_dotenv
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_community.utilities import SQLDatabase
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent
from data.system_prompt_sql_operations import sql_system_prompt

load_dotenv()

db = SQLDatabase.from_uri("sqlite:///askbuddy.db")

db.run("""
       CREATE TABLE IF NOT EXISTS taskbuddy  
       (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            title TEXT not null, 
            description TEXT,
            status TEXT not null check (status in ('pending', 'in_progress', 'completed')) DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)


llm_model = ChatGroq(model="openai/gpt-oss-20b", streaming=True, verbose=True)
toolkit = SQLDatabaseToolkit(db=db, llm=llm_model)
tools = toolkit.get_tools()
in_memory_saver = InMemorySaver()
system_prompt = sql_system_prompt


agent = create_agent(
    model=llm_model,
    tools=tools,
    system_prompt=sql_system_prompt,
    checkpointer=in_memory_saver
)

while True:
    query = input("user: ")
    
    if(query.lower() in ["exit", "quit"]):
        print("Exiting the chat. Goodbye!")
        break
    
    response = agent.invoke(
        {"messages":[{"role": "user", "content": query}]},
        {"configurable":{"thread_id": "thread_1"}}
    )

    print("Assistant:", response["messages"][-1].content)


