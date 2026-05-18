from langchain_chroma import Chroma
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_classic.schema import Document
load_dotenv()

model = HuggingFaceEmbeddings(
    model_name= "sentence-transformers/all-MiniLM-L6-v2"
)
doc1 = Document(
    page_content="Virat kohli is one of most finest batsman in IPL history. He plays for the Royal Challengers Banglore team. He has the highest runs in the ODI format",
    metadata={"team": "Royal Challengers Banglore"}
)

doc2 = Document(
    page_content="Rohit sharma is the captain of the team Mumbai Indians. He is the top batsman of his team",
    metadata={"team":"Mumbai Indians"}
)

doc3 = Document(
    page_content="MS Dhoni also knows as thala. He is known as the GOAT in the Cricket history. He is wicketkeep and a batsman of Chennai Super Kings Team",
    metadata={"team":"Chennai Super Kings"}
)

doc4 = Document(
    page_content="Mohammad Siraj is a well know fast bowler in RCB. recently he was traded to Gujrat titans team",
    metadata={"team": "Gujrat Titans"}
)

documents = [doc1,doc2,doc3,doc4]

vector_store = Chroma(
    embedding_function=model,
    persist_directory="chroma_db",
    collection_name='sample'
)

vector_store.add_documents(
    documents,
    ids=["doc1","doc2","doc3","doc4"])

l = vector_store.similarity_search(
    query="batsman",
    k=3
)
print(l)

