from pydantic import BaseModel, Field
from typing import List


class TranscriptSegment(BaseModel):
    text: str = Field(..., description="The transcribed text segment.")
    start: float = Field(..., description="The start time of the segment in seconds during the audio.")
    duration: float = Field(..., description="The duration of the segment in seconds.")


class RawTranscript(BaseModel):
    video_id: str = Field(..., description="The unique identifier for the video.")
    url: str = Field(..., description="The URL of the video.")
    title: str = Field(..., description="The title of the video.")
    duration: int = Field(..., description="The total duration of the video in seconds.")
    transcript: List[TranscriptSegment] = Field(..., description="A list of transcribed segments from the video.")
    full_text: str = Field(..., description="The complete transcribed text of the video.")


class Chapter(BaseModel):
    start_ts: float = Field(description="Starting timestamp in seconds")
    end_ts: float = Field(description="Ending timestamp in seconds")
    title: str = Field(description="Concise chapter title")
    summary: str = Field(description="Brief chapter summary")


class ImportantQuote(BaseModel):
    timestamp: float = Field(description="Timestamp of the quote in seconds")
    quote: str = Field(description="The important quote text")


class GlossaryTerm(BaseModel):
    term: str = Field(description="The technical term or concept")
    definition: str = Field(description="Clear definition or explanation")
    
class Summary(BaseModel):
    """Summary of the video including TL;DR and main points"""
    tldr: str = Field(description="Concise 2-3 sentence video summary")
    main_points: List[str] = Field(
        description="List of 5-10 key takeaways",
        min_length=5,
        max_length=10
    )


class ProcessedVideo(BaseModel):
    video_id: str = Field(..., description="The unique identifier for the video.")
    url: str = Field(..., description="The URL of the video.")
    title: str = Field(..., description="The title of the video.")
    duration: int = Field(..., description="The total duration of the video in seconds.")
    chapters: List[Chapter] = Field(..., description="A list of chapters in the video.")
    tldr: str = Field(..., description="TL;DR of the video in 2-3 sentences.")
    main_points: List[str] = Field(..., description="Key takeaways from the video (5-10 points).")
    important_quotes: List[ImportantQuote] = Field(..., description="Notable quotes from the video with timestamps (3-5 quotes).")
    glossary: List[GlossaryTerm] = Field(..., description="List of important terms and their definitions from the video.")