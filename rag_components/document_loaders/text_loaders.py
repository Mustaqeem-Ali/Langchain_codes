from langchain_community.document_loaders.text import TextLoader
from langchain_core.runnables import RunnableLambda
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

def text_loader(path):
    text_loader = TextLoader(path,autodetect_encoding=True)
    document = text_loader.load()
    return document[0].page_content

lambda_fucntion = RunnableLambda(text_loader)


prompt = PromptTemplate(
    template="Write a poem from the given text,\n {text}",
    input_variables=["text"]
)
parser = StrOutputParser()

chain = lambda_fucntion | prompt | model | parser

res = chain.invoke("docu.txt")

print(res)