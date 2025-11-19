from pathlib import Path
from schema import ProcessedVideo


def slugify(text: str) -> str:
    """Convert title to slug"""
    import re
    text = re.sub(r'[^\w\s-]', '', text.lower())
    return re.sub(r'[-\s]+', '-', text)[:50]


def format_timestamp(seconds: float) -> str:
    """Format seconds to MM:SS"""
    mins = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{mins:02d}:{secs:02d}"


def generate_markdown(processed: ProcessedVideo) -> str:
    """Generate comprehensive markdown output"""
    
    md = f"""# {processed.title}

**Video ID:** `{processed.video_id}`  
**URL:** {processed.url}  
**Duration:** {processed.duration // 60}m {processed.duration % 60}s

---

## 📝 TL;DR

{processed.tldr}

---

## 🎯 Main Points

"""
    
    for i, point in enumerate(processed.main_points, 1):
        md += f"{i}. {point}\n"
    
    md += "\n---\n\n## 📚 Chapters\n\n"
    
    for i, chapter in enumerate(processed.chapters, 1):
        start_time = format_timestamp(chapter.start_ts)
        end_time = format_timestamp(chapter.end_ts)
        
        md += f"""### {i}. {chapter.title}
⏰ **{start_time} - {end_time}**

{chapter.summary}

"""
    
    if processed.important_quotes:
        md += "---\n\n## 💬 Important Quotes\n\n"
        
        for quote in processed.important_quotes:
            timestamp = format_timestamp(quote.timestamp)
            md += f'> "{quote.quote}"\n>\n> — ⏰ {timestamp}\n\n'
    
    if processed.glossary:
        md += "---\n\n## 📖 Glossary\n\n"
        
        for term in processed.glossary:
            md += f"**{term.term}**  \n{term.definition}\n\n"
    
    md += f"""---

*Generated with YouTube Transcript Processor*
"""
    
    return md


def save_markdown(processed: ProcessedVideo) -> str:
    """Save markdown to file"""
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    
    slug = slugify(processed.title or processed.video_id)
    filename = output_dir / f"{slug}.md"
    
    markdown_content = generate_markdown(processed)
    filename.write_text(markdown_content, encoding="utf-8")
    
    return str(filename)
