#Creating youtube transcript api

from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled

def get_youtube_transcript_ytId(id):
    try:
        api = YouTubeTranscriptApi()
        #getting a list of transcripts along with their time line
        transcript_list = api.fetch(
            video_id=id
        )
        transcript = " ".join([chunk.text for chunk in transcript_list])

        return transcript
    except Exception as e:
        return f"There are no transcripts available for this particular video or this is the error \n{e}"


