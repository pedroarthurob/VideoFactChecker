from youtube_transcript_api import YouTubeTranscriptApi


def main():
    ytt = YouTubeTranscriptApi()
    transcript = ytt.fetch("WLY7rEEmBk8", languages=["pt"])
    for s in transcript:
        print(s)


if __name__ == "__main__":
    main()
