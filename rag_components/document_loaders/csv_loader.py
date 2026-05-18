from langchain_community.document_loaders import CSVLoader

path = "document_.csv"

loader = CSVLoader(path)

res = loader.load()

print(res)