from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
import os
os.environ['HF_HOME'] = 'D:/huggingFaceCache'
from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="google/gemma-4-31B-it",
    task="text-generation"
    )

# )
# llm = HuggingFacePipeline.from_model_id(
#     model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
#     task="text-generation",
#     pipeline_kwargs=dict(
#         temperature=0.5,
#         max_new_tokens=100,

#     )
# )
model = ChatHuggingFace(llm=llm)

template1 = PromptTemplate(
    template="Explain about {topic} in concise manner",
    input_variables=["topic"]
)

template2 = PromptTemplate(
    template="summarize the following text in 5 lines \n {text}",
    input_variables=["text"]
)
response1 = model.invoke(template1.invoke({"topic":"black holes"}))
response2 = model.invoke(template2.invoke({"text":response1.content}))


print(response2.content)
