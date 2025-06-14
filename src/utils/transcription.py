from youtube_transcript_api import YouTubeTranscriptApi


def transcription(video_id: str, language: str = "pt") -> str:
    """
    Transcribe a video from YouTube.

    Args:
        video_id: The ID of the video to transcribe.

    Returns:
        The transcribed text of the video.
    """
    ytt = YouTubeTranscriptApi()
    transcript = ytt.fetch(video_id, languages=[language])
    complete_text = " ".join([s.text for s in transcript])
    return complete_text
