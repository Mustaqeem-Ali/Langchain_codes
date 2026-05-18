from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader

loader = DirectoryLoader(
    path="newFolder",
    glob="*.pdf",
    loader_cls= PyPDFLoader
)

pages = loader.load()

print(pages[0].page_content)
print(pages[1].metadata)
