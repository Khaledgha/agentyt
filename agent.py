from pydantic_ai import Agent
import asyncio
from schema import ( RawTranscript, 
    ProcessedVideo, 
    Chapter, 
    ImportantQuote, 
    GlossaryTerm,
    Summary)
from config import settings
from preprocessing import format_timestamp

chapter_agent = Agent(
    model = settings.openai_chat_model,
    output_type = ProcessedVideo,
    system_prompt="""You are an expert video content analyzer and summarizer.

Your task is to analyze YouTube video transcripts and extract:
1. **Chapters**: Logical sections with timestamps, titles, and summaries
2. **TL;DR**: A concise 2-3 sentence summary of the entire video
3. **Main Points**: 5-10 key takeaways or insights
4. **Important Quotes**: 3-5 memorable or impactful quotes with exact timestamps
5. **Glossary**: Technical terms, concepts, or jargon explained

Guidelines:
- Be accurate with timestamps (use the ts= markers in the transcript)
- Make chapters logical and non-overlapping
- Extract quotes word-for-word from the transcript
- Define terms that might be unfamiliar to a general audience
- Keep summaries clear and concise
"""

)

async def extract_chapters_only(transcript_text: str, duration: int) -> list[Chapter]:
    chapter_agent = Agent(
        model=settings.openai_chat_model,
        output_type=list[Chapter],
        system_prompt="""Extract 5-10 logical chapters from the video transcript.
        Each chapter should cover a distinct topic or section.
        Ensure timestamps are accurate and chapters don't overlap."""
    )
    
    user_message = f"""
                Video duration: {duration} seconds

                Extract chapters from this transcript:
                {transcript_text} 
                """
    result = await chapter_agent.run(user_message)
    return result.output


async def extract_quotes(transcript_text: str) -> list[ImportantQuote]:
    quote_agent = Agent(
        model=settings.openai_chat_model,
        output_type=list[ImportantQuote],
        system_prompt="""Extract 3-5 impactful, memorable, or insightful quotes.
        Find quotes that capture key insights, wisdom, or memorable statements.
        Extract them word-for-word and include accurate timestamps."""
    )
    
    user_message = f"""
                Extract important quotes from this transcript:
                {transcript_text} 
                """
    result = await quote_agent.run(user_message)
    return result.output

async def extract_glossary(transcript_text: str) -> list[GlossaryTerm]:
    glossary_agent = Agent(
        model=settings.openai_chat_model,
        output_type=list[GlossaryTerm],
        system_prompt="""Identify technical terms, jargon, or concepts that need explanation.
        Provide clear, concise definitions for each term.
        Focus on terms that might be unfamiliar to a general audience."""
    )
    
    user_message = f"""
                Extract and define important terms from this transcript:
                {transcript_text} 
                """
    result = await glossary_agent.run(user_message)
    return result.output

async def generate_summary_and_points(transcript_text: str, chapters: list[Chapter]) -> tuple[str, list[str]]:
    """Generate TL;DR and main points"""
    summary_agent = Agent(
        model=settings.openai_chat_model,
        output_type=Summary,
        system_prompt="""You are an expert video summarizer.
        
        Create a concise TL;DR (2-3 sentences) and extract 5-10 main points.
        Main points should be specific, actionable insights or key learnings.
        
        IMPORTANT: You must return your response in the exact structured format required.
        Do not return plain text - use the provided schema."""
    )
    
    chapter_summary = "\n".join([
        f"- [{format_timestamp(ch.start_ts)}] {ch.title}: {ch.summary}" 
        for ch in chapters
    ])
    
    user_message = f"""
Based on these chapters and the transcript, create a TL;DR and extract main points:

**Chapters Summary:**
{chapter_summary}

**Full Transcript (sample):**
{transcript_text}

Provide:
1. A TL;DR that captures the essence of the video in 2-3 sentences
2. 5-10 specific main points or key takeaways from the content
"""
    
    result = await summary_agent.run(user_message)
    return result.output.tldr, result.output.main_points





async def process_video_comprehensive(raw_transcript: RawTranscript) -> ProcessedVideo:
    """
    Maximum parallelization - all tasks run simultaneously
    """
    
    print("  → Running AI analysis in parallel...")
    
    # Create tasks
    chapter_task = extract_chapters_only(raw_transcript.full_text, raw_transcript.duration)
    quotes_task = extract_quotes(raw_transcript.full_text)
    glossary_task = extract_glossary(raw_transcript.full_text)
    

    chapters, quotes, glossary = await asyncio.gather(
        chapter_task,
        quotes_task,
        glossary_task
    )
    print("  → Generating summary (depends on chapters)...")

    tldr, main_points = await generate_summary_and_points(
        raw_transcript.full_text, 
        chapters
    )
    return ProcessedVideo(
        video_id=raw_transcript.video_id,
        url=raw_transcript.url,
        title=raw_transcript.title,
        duration=raw_transcript.duration,
        chapters=chapters,
        tldr=tldr,
        main_points=main_points,
        important_quotes=quotes,
        glossary=glossary
    )
