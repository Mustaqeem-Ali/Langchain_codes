from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
load_dotenv()

model = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2",
    output_dimensionality=20
)

result = model.embed_query("what is the main reason of recession in India?")

print(result)

