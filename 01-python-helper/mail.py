items = _items

response = items[0]["json"]

choices = response.get("choices", [])

if not choices:
    raise Exception("Groq API response does not contain choices")

message = choices[0].get("message", {})
summary = message.get("content", "")

if not summary:
    raise Exception("AI Summary content not found")

return [
    {
        "json": {
            "subject": "Daily Tech Career Digest - AI News",
            "main_heading": "Daily Tech Career Digest",
            "ai_heading": "AI Summary",
            "summary": summary.strip()
        }
    }
]
