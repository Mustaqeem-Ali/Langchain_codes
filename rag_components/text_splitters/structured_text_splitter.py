from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader
path = "c:/Users/musta/Downloads/example.pdf"

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 50,
    chunk_overlap = 5
)

text =  """Enabling a floating YouTube miniplayer (Picture-in-Picture or PiP) allows you
 to watch videos while using other apps or browsing other websites. The method differs 
 based on whether you are using a desktop or mobile device.On Desktop (Chrome, Edge, 
 Brave)You can use the browser's built-in PiP mode, which works on Windows and macOS.
 Open the YouTube video in your browser.Right-click twice on the video player. Note: You 
 must right-click once, then right-click again in a slightly different spot to bypass 
 the standard YouTube menu.Select "Picture in picture" from the browser menu.The video 
 will now float on top of other windows. You can drag it to move it or resize it by 
 dragging its corners.This video demonstrates how to use the double right-click method 
 on desktop:"""

def text_splitter(text):
    return splitter.split_text(text)
print(text_splitter(text))
    
