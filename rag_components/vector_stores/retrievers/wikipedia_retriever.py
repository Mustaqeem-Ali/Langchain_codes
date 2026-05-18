from langchain_community.retrievers import WikipediaRetriever

retriever = WikipediaRetriever(top_k_results=2)

query = "what is the effect of US Iran on Indian Economy?"

result = retriever.invoke(query)

for i, doc in enumerate(result):
    print(f"{i+1}\n ",doc.page_content)
    print("\n\n")

from langchain_google_genai import Chat