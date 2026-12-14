from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
model = ChatGroq(model="llama-3.3-70b-versatile")

chat_template = ChatPromptTemplate([
    ('system', "you are a helpful {domain} expert"),
    ('human', "Explain in simple terms, What is {topic}")
])

prompt = chat_template.invoke({"domain": "Maths", "topic": "algebra"})

print(prompt)