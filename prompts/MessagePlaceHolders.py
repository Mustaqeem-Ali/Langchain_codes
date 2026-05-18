from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv
load_dotenv()


template = ChatPromptTemplate([
    ('system', "You are a helpful assistant that provides concise answers to user questions. Answer in plain text without using any Markdown formatting or asterisks."),
    MessagesPlaceholder(variable_name="history"),
    ('human', "{input}")
])
conversation_history = []

with open("conversation_history.txt","r") as f:
    conversation_history.extend(f.readlines())
print(conversation_history)

user_input = input("user: ")
messages = template.invoke({
    "history":conversation_history,
    "input": user_input
})

print(messages)