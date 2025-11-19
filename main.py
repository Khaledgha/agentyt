import asyncio
from preprocessing import preprocess_video
from agent import process_video_comprehensive  # or process_video_single_pass
from output import save_markdown


async def process_video(url: str):
    """Main processing pipeline"""
    
    print(f"🎬 Processing: {url}\n")
    
    # Step 1: Preprocessing
    print("📝 Fetching transcript...")
    raw_transcript = preprocess_video(url)
    print(f"✓ Title: {raw_transcript.title}")
    print(f"✓ Duration: {raw_transcript.duration}s")
    print(f"✓ Transcript: {len(raw_transcript.transcript)} segments\n")
    
    # Step 2: LLM processing (comprehensive multi-agent approach)
    print("🤖 Analyzing with AI...")
    processed = await process_video_comprehensive(raw_transcript)
    print(f"✓ Chapters: {len(processed.chapters)}")
    print(f"✓ Quotes: {len(processed.important_quotes)}")
    print(f"✓ Glossary: {len(processed.glossary)} terms")
    print(f"✓ Main points: {len(processed.main_points)}\n")
    
    # Step 3: Save output
    print("💾 Saving markdown...")
    filepath = save_markdown(processed)
    print(f"✓ Saved to: {filepath}\n")
    
    return processed


async def main():
    print("=" * 60)
    print("YouTube Transcript Processor")
    print("=" * 60)
    
    url = input("\n🔗 Paste YouTube URL: ")
    
    if not url:
        print("❌ No URL provided")
        return
    
    try:
        result = await process_video(url)
        
        print("\n✨ Analysis Complete!")
        print(f"\n📊 Summary:")
        print(f"   • {len(result.chapters)} chapters")
        print(f"   • {len(result.main_points)} key points")
        print(f"   • {len(result.important_quotes)} quotes")
        print(f"   • {len(result.glossary)} glossary terms")
        print(f"\n💡 TL;DR: {result.tldr[:100]}...")
        
    except ValueError as e:
        print(f"\n{e}")
        print("\n💡 Tip: Find shorter videos on YouTube")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease check:")
        print("  • Video has English captions/subtitles")
        print("  • Your internet connection is stable")


if __name__ == "__main__":
    asyncio.run(main())
