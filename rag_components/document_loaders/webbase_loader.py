from langchain_community.document_loaders import WebBaseLoader

url = "https://stackoverflow.com/questions/19524374/how-to-install-beautifulsoup4-for-python-3-with-pip-confused"

loader = WebBaseLoader(url)


res = loader.load()

print(res[0].page_content)