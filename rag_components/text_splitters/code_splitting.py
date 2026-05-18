from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

code = """
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from pydantic import BaseModel, Field
from typing import Literal
from dotenv import load_dotenv
load_dotenv()
from langchain_core.runnables import RunnableBranch, RunnableLambda

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

class ReviewResponse(BaseModel):
    response : Literal["positive", "negative"] = Field(description="The response for the review")

str_parser = StrOutputParser()
pydantic_parser = PydanticOutputParser(pydantic_object=ReviewResponse)

template1 = PromptTemplate(
    template="Classify the following sentiment into positive, negative from the following text\n {text} {output_format}",
    input_variables=["text"],
    partial_variables={"output_format": pydantic_parser.get_format_instructions()}
)
template2 = PromptTemplate(
    template="Give me a proper response for a negative review from the following text:\n {text}",
    input_variables=["text"]
)
template3 = PromptTemplate(
    template="Give me a proper response for a positive review from the following text:\n {text}",
    input_variables=["text"]
)

conditional_chain = RunnableBranch(
    (lambda x: x.response == "positive" , template3 | model | str_parser),
    (lambda x: x.response == "negative" , template2 | model | str_parser),
    RunnableLambda(lambda x: "Could not classify the review as positive or negative")
)
main_chain = template1 | model | pydantic_parser | conditional_chain
response = main_chain.invoke({"text": "Lava mobiles are the worst. I am very disappointed with the product and the customer service."})
print(response)
print()
print(main_chain.get_graph().draw_ascii())


"""

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=50,   
    chunk_overlap=0
)

res = splitter.split_text(code)

print(res)