from langchain_text_splitters import CharacterTextSplitter

text = """Enabling a floating YouTube miniplayer (Picture-in-Picture or PiP) allows you
 to watch videos while using other apps or browsing other websites. The method differs 
 based on whether you are using a desktop or mobile device.On Desktop (Chrome, Edge, 
 Brave)You can use the browser's built-in PiP mode, which works on Windows and macOS.
 Open the YouTube video in your browser.Right-click twice on the video player. Note: You 
 must right-click once, then right-click again in a slightly different spot to bypass 
 the standard YouTube menu.Select "Picture in picture" from the browser menu.The video 
 will now float on top of other windows. You can drag it to move it or resize it by 
 dragging its corners.This video demonstrates how to use the double right-click method 
 on desktop:"""
splitter = CharacterTextSplitter(
    chunk_size=50,
    chunk_overlap=0,
    strip_whitespace=False,
    separator=""
    )
def text_splitter(text):
    res = splitter.split_text(text)
    return res

def document_splitter(path):
    from langchain_community.document_loaders import PyPDFLoader
    loader = PyPDFLoader(path)
    documents = loader.load()

    res = splitter.split_documents(documents)
    print(res[1].page_content)
document_splitter("c:/Users/musta/Downloads/example.pdf")

