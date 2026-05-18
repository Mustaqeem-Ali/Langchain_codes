from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv
load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

messages = [
    SystemMessage(content="You are an assistant that provides helpful "
    "and concise answers to user questions.Answer in plain text without using any " \
    "Markdown formatting or asterisks.")
]

while True:
    user_input = input("User: ")
    if user_input.lower() in set(["exit", "quit"]):
        break
    messages.append(HumanMessage(content=user_input))
    result = model.invoke(messages)
    print(f"Assistant: {result.content}")
    messages.append(AIMessage(content=result.content))
print("Chat Ended.")
print(f"\nConversation History:\n{messages}")

