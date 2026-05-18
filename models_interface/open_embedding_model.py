from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
from torch import cosine_similarity
import torch
load_dotenv()

model = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2")


document = [
    "The cat is on the table.",
    "The dog is in the garden.",
    "The bird is flying in the sky.",
    "The fish is swimming in the water."
]
# Embed each document separately
embedding = [model.embed_query(doc) for doc in document]
query = "Where is the cat?"
query_embedding = model.embed_query(query)

similarity_scores = cosine_similarity(
    torch.tensor([query_embedding]),
    torch.tensor(embedding),
    dim=1
)
result = sorted(list(enumerate(similarity_scores.tolist())),key=lambda x:x[1],reverse=True)
print(result)

print("Query:",query)

print(document[result[0][0]])
