from youtube_transcript_api import YouTubeTranscriptApi


def get_transcript(video_id):
    """
    Fetches transcript from YouTube.
    """

    ytt_api = YouTubeTranscriptApi()

    transcript = ytt_api.fetch(video_id)

    return transcript


def clean_transcript(transcript):
    """
    Cleans transcript into a format suitable for RAG.
    """

    segments = []

    full_text = ""

    for snippet in transcript:

        cleaned_text = snippet.text.strip()

        segments.append(
            {
                "text": cleaned_text,
                "start": snippet.start
            }
        )

        full_text += cleaned_text + " "

    return {
        "full_text": full_text.strip(),
        "segments": segments
    }


# ------------------- Testing -------------------

if __name__ == "__main__":

    video_id = "dQw4w9WgXcQ"

    transcript = get_transcript(video_id)

    cleaned = clean_transcript(transcript)

    print(cleaned)