from langchain_text_splitters import TextSplitter
from time import perf_counter
text = '''Enabling a floating YouTube miniplayer (Picture-in-Picture or PiP) allows you
 to watch videos while using other apps or browsing other websites. The method differs 
 based on whether you are using a desktop or mobile device.On Desktop (Chrome, Edge, 
 Brave)You can use the browser's built-in PiP mode, which works on Windows and macOS.
 Open the YouTube video in your browser.Right-click twice on the video player. Note: You 
 must right-click once, then right-click again in a slightly different spot to bypass 
 the standard YouTube menu.Select "Picture in picture" from the browser menu.The video 
 will now float on top of other windows. You can drag it to move it or resize it by 
 dragging its corners.This video demonstrates how to use the double right-click method 
 on desktop:'''
try:
    splitter = TextSplitter(chunk_size=50, chunk_overlap=0, strip_whitespace='')
    print('Created', type(splitter))
    start = perf_counter()
    res = splitter.split_text(text)
    print('Elapsed', perf_counter() - start)
    print('Result', res)
except Exception as e:
    print('ERROR', type(e).__name__, e)
