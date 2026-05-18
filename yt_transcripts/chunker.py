from langchain_core.documents import Document
from langchain_classic.text_splitter import RecursiveCharacterTextSplitter
def create_chunks(transcripts):
    doc = Document(
        transcripts
    )
    split_text = RecursiveCharacterTextSplitter(
        chunk_size = 1000,
        chunk_overlap=200
    )

    chunks = split_text.split_documents([doc])
    print(type(chunks[0]))
    return chunks