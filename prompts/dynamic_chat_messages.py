from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
template = ChatPromptTemplate.from_messages([
    ("system", "You are a {role}"),
    ("human", "what is the capital of {country}?"),
])
messages = template.invoke(
    {
        "role": "helpful assistant",
        "country": "France"
    }
)
print(messages)
