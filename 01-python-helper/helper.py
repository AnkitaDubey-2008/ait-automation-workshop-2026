# -----------------------------------------
# AI NEWS DIGEST - PYTHON DATA PROCESSING
# -----------------------------------------

# 1. Get all incoming articles
items = _items

# 2. Create an empty list
articles = []

# 3. Process each article
for item in items:

    data = item["json"]

    title = data.get("title", "")
    link = data.get("link", "")

    # Convert title into lowercase
    title_lower = title.lower()

    # Split title into individual words
    title_words = title_lower.split()

    # Create a dictionary for each article
    article = {
        "sr_no": len(articles) + 1,
        "title": title,
        "title_lower": title_lower,
        "title_words": title_words,
        "word_count": len(title_words),
        "link": link
    }

    # Add dictionary to the list
    articles.append(article)

# 4. Return all articles as one item
return [
    {
        "json": {
            "total_articles": len(articles),
            "articles": articles
        }
    }
]
