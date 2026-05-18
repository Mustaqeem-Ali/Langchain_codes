from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
from langchain_classic.retrievers.multi_query import MultiQueryRetriever
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
class Vector_store:
    def __init__(self):
        r = self.vector_store.as_retriever(search_kwargs={"k":4})
        llm = HuggingFaceEndpoint(
            repo_id="google/gemma-4-31B-it",
            task="text-generation"
        )
        
        self.vector_store = Chroma(
            embedding_function=HuggingFaceEmbeddings(
                model_name="sentence-transformers/all-MiniLM-L6-v2"
            ),
            persist_directory="youtube_db",
            collection_name="youtube_transcripts",
        )

        self.retriever = MultiQueryRetriever.from_llm(
            retriever=r,
            llm=ChatHuggingFace(llm=llm)
        )
    def add_documents(self,docs):
        if isinstance(docs[0],Document):
            self.vector_store.add_documents(docs)
            return True
        else:
            return False
    def search(self,query):
        return self.retriever.invoke(query)
    
