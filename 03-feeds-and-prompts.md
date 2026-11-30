# Tested RSS Feeds & AI Prompts for Lab Exercises

## 1. Free, Login-Free RSS Feeds (Paste into HTTP Request URL)
- **Hacker News Top Tech:** `https://hnrss.org/frontpage`
- **Hacker News Startup & Tech Jobs:** `https://hnrss.org/jobs`
- **Python Official Blog:** `https://feeds.feedburner.com/PythonInsider`
- **FreeCodeCamp Tutorials & News:** `https://www.freecodecamp.org/news/rss/`
- **TechCrunch AI News:** `https://techcrunch.com/category/artificial-intelligence/feed/`

*(Tip: Every feed above uses standard RSS XML, so `XML` -> `Split Out` with `rss.channel.item` works without changing any settings.)*

---

## 2. Copy-Paste AI Prompts for Day 4 & Day 5

### Prompt A — Student Tech News Summarizer
```text
You are a helpful tech mentor for B.Tech students.
Summarize the article below in simple, clear English:

Title: {{ $json.title }}
Details: {{ $json.description }}

Return strictly 3 short bullet points:
- What happened:
- Why it matters for engineering students:
- Key technology or skill mentioned:
