text =  """Enabling a floating YouTube miniplayer (Picture-in-Picture or PiP) allows you
 to watch videos while using other apps or browsing other websites. The method differs 
 based on whether you are using a desktop or mobile device.On Desktop (Chrome, Edge, 
 Brave)You can use the browser's built-in PiP mode, which works on Windows and macOS.
 Open the YouTube video in your browser.Right-click twice on the video player. Note: You 
 must right-click once, then right-click again in a slightly different spot to bypass 
 the standard YouTube menu.Select "Picture in picture" from the browser menu.The video 
 will now float on top of other windows. You can drag it to move it or resize it by 
 dragging its corners.This video demonstrates how to use the double right-click method 
 on desktop:
 
 My name is Mustaqeem ali and i have currently completed my studies from an engineering college called iare
 it was a mix of experieces of every emotion and situations, at some point of time i hated to be here but now 
 i miss them a lot
 """

from langchain_experimental.text_splitter import SemanticChunker
from dotenv import load_dotenv
load_dotenv()

from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


splitter = SemanticChunker(
    embedding,
    breakpoint_threshold_type="standard_deviation",
    breakpoint_threshold_amount=1
)
res = splitter.create_documents([text])

print(len(res))
print(res[1])