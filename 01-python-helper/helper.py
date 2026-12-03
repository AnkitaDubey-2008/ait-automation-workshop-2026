articles = [
    {
        "title": "Python Developer Internship 2026",
        "link": "https://example.com/internship",
        "description": "A company announces Python internship opportunities for students."
    },
    {
        "title": "New Artificial Intelligence Technology",
        "link": "https://example.com/ai-news",
        "description": "A new AI tool helps developers improve productivity."
    },
    {
        "title": "Web Developer Hiring Update",
        "link": "https://example.com/jobs",
        "description": "A company has announced new web developer job openings."
    }
]

career_keywords = [
    "internship",
    "intern",
    "career",
    "job",
    "hiring",
    "placement",
    "recruitment"
]

tech_keywords = [
    "artificial intelligence",
    "technology",
    "python",
    "programming",
    "software",
    "machine learning",
    "cybersecurity",
    "coding",
    "developer",
    "startup"
]

processed_items = []

for article in articles:

    title = str(article.get("title") or "").strip()
    link = str(article.get("link") or "").strip()
    description = str(article.get("description") or "").strip()

    description = " ".join(description.split())

    text = (title + " " + description).lower()

    if any(word in text for word in career_keywords):
        category = "Career / Internship"

    elif any(word in text for word in tech_keywords) or " ai " in (" " + text + " "):
        category = "AI & Tech"

    else:
        category = "General Update"

    processed_items.append({
        "json": {
            "title": title,
            "link": link,
            "description": description,
            "category": category
        }
    })

return processed_items
