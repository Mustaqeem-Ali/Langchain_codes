from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel,EmailStr,Field
from typing import Optional,Literal
from dotenv import load_dotenv
load_dotenv()
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

class User(BaseModel):
    name: str = Field(description="Name of the user")
    email: EmailStr = Field(description="Email of the user")
    city : str = Field(description="name of the city where the user belongs to")

parser = PydanticOutputParser(pydantic_object=User)

template = PromptTemplate(
    template="Extract the name, email and city of the user from the following text : {text}\n {format_instructions}",
    input_variables=["text"],
    partial_variables={"format_instructions": parser.get_format_instructions()}
)

chain = template | model | parser

response = chain.invoke({"text":"My name is John Doe, I live in New York and my email is yoir@gmail.com"})

print(response)

