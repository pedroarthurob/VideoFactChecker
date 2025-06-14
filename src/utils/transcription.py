import re

from youtube_transcript_api import YouTubeTranscriptApi


def _is_youtube_url(url: str) -> bool:
    print(url)
    pattern = r'^(https?://)?(www\.)?(youtube\.com|youtu\.be)/.+$'
    return bool(re.match(pattern, url, re.IGNORECASE))


def _params_to_dict(raw_params: str) -> dict:
    result = {}
    params = raw_params.split("&")
    for param in params:
        k, v = param.split("=")[0], param.split("=")[1]
        result[k] = v
    return result


def _get_video_id(url: str) -> str:
    if "shorts" in url:
        return url.split("/")[-1]
    else:
        params = url.split("?")[1]
        params = _params_to_dict(params)
        return params["v"]


def transcription(url: str, language: str = "pt") -> str:
    """
    Transcribe a video from YouTube.

    Args:
        video_id: The ID of the video to transcribe.

    Returns:
        The transcribed text of the video.
    """
    ytt = YouTubeTranscriptApi()
    if _is_youtube_url(url):
        video_id = _get_video_id(url)
    else:
        raise Exception("A URL não pertence ao domínio do YouTube.")
    transcript = ytt.fetch(video_id, languages=[language])
    complete_text = " ".join([s.text for s in transcript])
    return complete_text


if __name__ == "__main__":
    print(transcription("https://www.youtube.com/shorts/hFd-tP3I9hw"))
