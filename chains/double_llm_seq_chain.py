'''
This example demonstrates how to create a double LLM chain using HuggingFace and Google Generative AI models. This is the example of sequential chaining.'''

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()
from pydantic import BaseModel, Field
from langchain_core.output_parsers import PydanticOutputParser, StrOutputParser


llm = HuggingFaceEndpoint(
    repo_id="google/gemma-4-31B-it",
    task="text-generation"
)
model1 = ChatHuggingFace(llm=llm)

model2 = ChatGoogleGenerativeAI(model="gemini-2.5-flash")


class TopicSummary(BaseModel):
    title : str = Field(description="The title of the topic")
    summary : str = Field(description="A brief explanation of the topic")
    key_points : list[str] = Field(description="A list of important points related to the topic")
    
structured_output_model = model2.with_structured_output(TopicSummary)


str_parser = StrOutputParser()
template1 = PromptTemplate(
    template="explain in detail about the following topic: {topic}",
    input_variables=["topic"]
)

template2 = PromptTemplate(
    template="write some important points from the following text: {text}",
    input_variables=["text"],
    
)
chain = template1 | model1 | str_parser| template2 | structured_output_model
response = chain.invoke("Artificial Intelligence")
print(response.model_dump_json(indent=4))




