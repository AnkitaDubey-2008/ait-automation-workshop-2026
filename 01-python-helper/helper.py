# Skilled.U — Practical Python for Automation (Alpine Institute of Technology)
# Run in Codespaces terminal: python 01-python-helper/helper.py

import json

# ---------------------------------------------------------
# STEP 1: Understand how data looks inside automation tools
# In Python, a list of dictionaries is identical to JSON items in n8n!
# ---------------------------------------------------------
raw_articles = [
    {
        "title": "   Python 3.13 Released with Faster Performance   ",
        "source": "Python Insider",
        "link": "https://example.com/python-313"
    },
    {
        "title": "Summer Software & AI Internship 2027 Applications Open",
        "source": "Hacker News Jobs",
        "link": "https://example.com/internship-2027"
    },
    {
        "title": "   Python 3.13 Released with Faster Performance   ",
        "source": "Python Insider",
        "link": "https://example.com/python-313"
    },
    {
        "title": "How Small Teams Build AI Agents with APIs",
        "source": "FreeCodeCamp",
        "link": "https://example.com/ai-agents"
    }
]

# ---------------------------------------------------------
# STEP 2: Clean text, remove duplicates, and tag categories
# (This is the exact logic you also build visually in n8n!)
# ---------------------------------------------------------
seen_links = set()
clean_digest = []

for item in raw_articles:
    # 1. Clean extra spaces around the title
    clean_title = item["title"].strip()
    link = item["link"].strip()

    # 2. Skip duplicates based on link
    if link in seen_links:
        continue
    seen_links.add(link)

    # 3. Classify using simple keyword rules
    lower_title = clean_title.lower()
    if "intern" in lower_title or "job" in lower_title or "career" in lower_title:
        tag = "Career Opportunity"
    elif "ai" in lower_title or "agent" in lower_title:
        tag = "AI & Automation"
    else:
        tag = "Tech Update"

    clean_digest.append({
        "tag": tag,
        "title": clean_title,
        "source": item["source"],
        "link": link
    })

# ---------------------------------------------------------
# STEP 3: Display human-readable output & JSON format
# ---------------------------------------------------------
print(f"Total raw items: {len(raw_articles)} | Clean unique items: {len(clean_digest)}\n")

for entry in clean_digest:
    print(f"[{entry['tag']}] {entry['title']} — ({entry['source']})")

print("\n--- How n8n sees this exact data (JSON format) ---")
print(json.dumps(clean_digest, indent=2))
