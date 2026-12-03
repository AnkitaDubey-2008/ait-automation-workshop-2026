processed_items = []

for item in _items:
    row = item["json"]

    title = (row.get("title") or "").strip()
    link = (row.get("link") or "").strip()
    description = " ".join(
        str(row.get("description") or "").split()
    )

    text = (title + " " + description).lower()

    career_keywords = [
        "internship", "intern", "career",
        "job", "hiring", "placement"
    ]

    tech_keywords = [
        "artificial intelligence", "technology",
        "python", "programming", "software",
        "machine learning", "developer", "ai"
    ]

    if any(word in text for word in career_keywords):
        category = "Career / Internship"

    elif any(word in text for word in tech_keywords):
        category = "AI & Tech"

    else:
        category = "General Update"

    if title:
        processed_items.append({
            "json": {
                "title": title,
                "link": link,
                "description": description,
                "category": category
            }
        })

return processed_items
