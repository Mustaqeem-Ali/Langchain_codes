from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="google/gemma-3-1b-it",
    task="text-generation"
)
model = ChatHuggingFace(llm=llm)

template1 = PromptTemplate(
    template="Explain about {topic} in concise manner",
    input_variables=["topic"]
)
template2 = PromptTemplate(
    template="summarize the following text in 5 lines \n {text}",
    input_variables=["text"]
)
parser = StrOutputParser()

chain = template1 | model | parser | template2 | model | parser 

response = chain.invoke({"topic":"black holes"})
print(response)
