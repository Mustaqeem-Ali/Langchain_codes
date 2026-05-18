from langchain_core.documents import Document
docs = [
    Document(page_content=(
        """The Grand Canyon is one of the most visited natural wonders in the world.
        Photosynthesis is the process by which green plants convert sunlight into energy.
        Millions of tourists travel to see it every year. The rocks date back millions of years."""
    ), metadata={"source": "Doc1"}),

    Document(page_content=(
        """In medieval Europe, castles were built primarily for defense.
        The chlorophyll in plant cells captures sunlight during photosynthesis.
        Knights wore armor made of metal. Siege weapons were often used to breach castle walls."""
    ), metadata={"source": "Doc2"}),

    Document(page_content=(
        """Basketball was invented by Dr. James Naismith in the late 19th century.
        It was originally played with a soccer ball and peach baskets. NBA is now a global league."""
    ), metadata={"source": "Doc3"}),

    Document(page_content=(
        """The history of cinema began in the late 1800s. Silent films were the earliest form.
        Thomas Edison was among the pioneers. Photosynthesis does not occur in animal cells.
        Modern filmmaking involves complex CGI and sound design."""
    ), metadata={"source": "Doc4"})
]

from langchain_community.vectorstores import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_classic.retrievers.document_compressors import LLMChainExtractor
from langchain_classic.retrievers.contextual_compression import ContextualCompressionRetriever
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI( #Creating a LLM Object
    model="gemini-2.5-flash"
)

embedding_model = GoogleGenerativeAIEmbeddings(#Creating a Embedding Model
    model="gemini-embedding-001"
)

vector_store = Chroma.from_documents( #Creating a Vector Store using the
    documents=docs,                   #provided documents and embedding model
    embedding = embedding_model,      
    collection_name="my_collection"
)

#Creating a Base Retriever from the created vector store
base_retriever = vector_store.as_retriever(search_kwargs={"k":2})

#Creating a LLM Chain extractor
compressor = LLMChainExtractor.from_llm(model)

contextual_Compression_retriever = ContextualCompressionRetriever(
    base_retriever=base_retriever,
    base_compressor=compressor
)

query = "what is photosynthesis?"

results = contextual_Compression_retriever.invoke(query)

for i, doc in enumerate(results):
    print(f"{i+1} --> {doc.page_content}\n")



