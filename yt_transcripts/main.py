from youtube_transcriptor import get_youtube_transcript_ytId
from chunker import create_chunks
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
from vector_store import Vector_store
from langchain_core.documents import Document
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from pydantic import BaseModel, Field
load_dotenv()
v = Vector_store()

while True:
    st = input("query or Youtube_ID or exit:").lower()
    if st== "query":
        base_model = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.3
    )


        parser = StrOutputParser()
        template = PromptTemplate(
            template="You have to analyse the given documents are the transcripts from a podcasts, i want you to verify the content in the docs with authentic resources, and then answer the query below \n documents = {docs} \n query={query}\n answer without any markdowns in it, just proper punctuations",
            input_variables=["docs","query"]
        )

        query = input("state the query --> ")

        chain = {
            "docs" : RunnableLambda(v.search),
            "query" : RunnablePassthrough()
        } | template | base_model | parser

        results = chain.invoke(query)

        print(results)
    elif st == "youtube_id":

        id = input("enter you id: ")

        chain = RunnableLambda(get_youtube_transcript_ytId) | RunnableLambda(create_chunks) | RunnableLambda(v.add_documents)

        results = chain.invoke(id)
    elif st == "exit" or st == "close":
        break
    else:
        print("Input is not correct")





