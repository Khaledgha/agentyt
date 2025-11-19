from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api import YouTubeTranscriptApi
from pytubefix import YouTube
from pytubefix.cli import on_progress
from schema import RawTranscript, TranscriptSegment


def extract_video_id(url: str) -> str:
    """Extract the video ID from a YouTube URL."""
    if not url or not url.strip():
        raise ValueError("URL cannot be empty")
    url = url.strip()
    if "v=" in url:
        return url.split("v=")[1].split("&")[0]
    elif "youtube.com/watch/" in url:
        return url.split("youtube.com/watch/")[1].split("?")[0]
    elif "youtu.be/" in url:
        return url.split("youtu.be/")[1].split("?")[0]
    elif "youtube.com/embed/" in url:
        return url.split("youtube.com/embed/")[1].split("?")[0]
    else:
        raise ValueError("Invalid YouTube URL")
    

def get_video_info(url: str) -> int:
    """Get the duration of the YouTube video in seconds."""
    yt = YouTube(url, on_progress_callback=on_progress)
    return yt.title, yt.length

def get_transcript(video_id: str) -> RawTranscript:
    """Fetch the transcript for a YouTube video and return it as a RawTranscript object."""
    ytt = YouTubeTranscriptApi()
    fetch_ts = ytt.fetch(video_id = video_id, languages=['en', 'de'])
    raw_ts = fetch_ts.to_raw_data()
    return [
        TranscriptSegment(
            text=entry['text'],
            start=entry['start'],
            duration=entry['duration']
        ) for entry in raw_ts
    ]
def format_duration(seconds: int) -> str:
    """Format seconds to MM:SS"""
    mins = seconds // 60
    secs = seconds % 60
    return f"{mins}:{secs:02d}"

def format_timestamp(seconds: float) -> str:
    """Helper to format seconds to MM:SS"""
    mins = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{mins:02d}:{secs:02d}"
def preprocess_video(url: str) -> RawTranscript:
    """Main preprocessing function"""
    print("  → Extracting video ID...")
    video_id = extract_video_id(url)
    
    print("  → Fetching video metadata...")
    title, duration = get_video_info(url)
    # Validation
    if duration is None:
        raise ValueError(" Could not retrieve video duration.")
    
    duration_formatted = format_duration(duration)
    
    if duration > 150:  # 150 sec
        raise ValueError(
            f"Video is too long: {duration_formatted} (max: 2:30)\n"
            f"Please use a video shorter than 2.5 minutes."
        )
    
    print(f"  ✓ Video duration: {duration_formatted}")
    transcript = get_transcript(video_id)
    
    print("  → Processing text...")
    full_text = " ".join([
        f"ts={seg.start:.1f} - {seg.text}" 
        for seg in transcript
    ])
    
    return RawTranscript(
        video_id=video_id,
        url=url,
        title=title,
        duration=duration,
        transcript=transcript,
        full_text=full_text
    )


