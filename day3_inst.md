# AI News Digest Automation with n8n, Python and Groq

A student project that builds an automated AI news digest using RSS, n8n, Python and the Groq API.

Students will learn how to:
- Fetch RSS feeds using an HTTP Request node.
- Convert XML data into JSON.
- Split a feed into individual article items.
- Select useful fields and filter articles.
- Remove duplicate articles.
- Process data using Python in n8n.
- Send structured data to the Groq API.
- Receive an AI-generated news digest.

**Important:** This guide uses the HTTP Request node with a **Bearer Auth** credential for Groq. It does not use the Basic LLM Chain or Groq Chat Model nodes.

---

## 1. What you need before starting

Prepare these items:

1. An n8n account.
2. Access to the GitHub repository shared by your instructor.
3. A Groq API key.
4. The Python file in this repository: `ai_news_digest.py`.

You do not need GitHub Codespaces, a local Python installation, or Python packages.

### Get a Groq API key

Open the Groq Console:

https://console.groq.com/keys

Create an API key and keep it private.

- Do not share your API key with classmates.
- Do not paste your API key into GitHub.
- Do not write your API key inside the Python code.
- Add it only to your own n8n credential.

---

## 2. Workflow overview

The workflow follows this sequence:

```text
Manual Trigger
      |
      v
HTTP Request (fetch RSS)
      |
      v
XML (convert XML to JSON)
      |
      v
Split Out (one item per article)
      |
      v
Edit Fields (keep title and link)
      |
      v
Filter (keep titles containing AI)
      |
      v
Remove Duplicates (compare article links)
      |
      v
Code in Python (process all articles)
      |
      v
HTTP Request1 (send articles to Groq)
      |
      v
[Next step: format and email the digest]
```

The RSS source used in this project is Hacker News RSS:

https://hnrss.org/frontpage

---

## 3. Configure each n8n node

### Node 1 — When clicking 'Execute workflow'

**Node type:** Manual Trigger

This node starts the workflow when you click **Execute workflow**.

No additional configuration is required.

### Node 2 — HTTP Request

**Purpose:** Fetch the RSS feed.

Set:

| Setting | Value |
|---|---|
| Method | GET |
| URL | `https://hnrss.org/frontpage` |

No authentication is required for this public RSS feed.

### Node 3 — XML

**Purpose:** Convert the XML response into JSON so that n8n can work with the article data.

Use the XML node's XML-to-JSON operation. If the node does not show the expected operation, check its configuration before continuing.

### Node 4 — Split Out

**Purpose:** Convert the RSS article array into separate n8n items.

Set:

| Setting | Value |
|---|---|
| Field to Split Out | `rss.channel.item` |

After this node, each article is handled as an individual n8n item.

### Node 5 — Edit Fields

**Purpose:** Keep only the fields required for this version of the project.

Create these two string fields:

| Field name | Expression |
|---|---|
| `title` | `{{ $json.title }}` |
| `link` | `{{ $json.link }}` |

In n8n, enter each value as an expression, using the expression editor.

**Note:** This version keeps only the article title and URL. It does not fetch the full article content.

### Node 6 — Filter

**Purpose:** Keep articles whose titles contain the keyword `AI`.

Configure a string condition:

| Setting | Value |
|---|---|
| Value 1 | `{{ $json.title }}` |
| Operation | Contains |
| Value 2 | `AI` |

The supplied workflow uses case-sensitive matching. If you want to include titles containing `ai`, `Ai`, or `AI`, turn off case sensitivity.

### Node 7 — Remove Duplicates

**Purpose:** Remove repeated articles.

Set:

| Setting | Value |
|---|---|
| Compare | Selected Fields |
| Fields to Compare | `link` |

This uses the article URL to identify duplicates.

### Node 8 — Code in Python

**Purpose:** Process the incoming articles using Python.

1. Add or open the Code node.
2. Set Language to **Python (Native)**.
3. Set Mode to **Run Once for All Items**.
4. Open `01-python-helper/helper.py` in this GitHub repository.
5. Click the file's **Copy raw file contents** option, or open the raw file and copy the complete code.
6. Return to the n8n Code node.
7. Select all existing code and replace it with the copied code.
8. Execute the node.

The Python file is provided separately in this repository.

#### What the Python code does

| Python concept | What it does in this project |
|---|---|
| Variables | Stores article titles and links |
| `for` loop | Processes each incoming article |
| Dictionary | Stores the details of one article |
| List | Stores all processed article dictionaries |
| `.get()` | Retrieves title and link values |
| `.lower()` | Converts the title to lowercase |
| `.split()` | Separates the title into words |
| `len()` | Counts the words and articles |
| `.append()` | Adds an article dictionary to the list |

#### Expected Python output structure

The Python node returns one n8n item containing a list of articles:

```json
{
  "total_articles": 2,
  "articles": [
    {
      "sr_no": 1,
      "title": "New AI model changes software development",
      "title_lower": "new ai model changes software development",
      "title_words": [
        "new",
        "ai",
        "model",
        "changes",
        "software",
        "development"
      ],
      "word_count": 6,
      "link": "https://example.com/article-1"
    },
    {
      "sr_no": 2,
      "title": "AI tools are transforming education",
      "title_lower": "ai tools are transforming education",
      "title_words": [
        "ai",
        "tools",
        "are",
        "transforming",
        "education"
      ],
      "word_count": 5,
      "link": "https://example.com/article-2"
    }
  ]
}
```

The example URLs and articles above are illustrative. Your actual output will contain data from the RSS feed.

### Node 9 — HTTP Request1 (Groq API)

**Purpose:** Send the processed articles to Groq and receive a news digest.

This project uses Groq's OpenAI-compatible Chat Completions API.

**Request settings:**

| Setting | Value |
|---|---|
| Method | POST |
| URL | `https://api.groq.com/openai/v1/chat/completions` |
| Authentication | Generic Credential Type |
| Generic Auth Type | Bearer Auth |
| Send Body | ON |
| Body Content Type | JSON |
| Specify Body | Using JSON |

#### Create the Bearer Auth credential

1. In the HTTP Request node, choose **Generic Credential Type**.
2. Select **Bearer Auth**.
3. Create a new credential.
4. Paste your own Groq API key into the token field.
5. Save the credential and select it in the HTTP Request node.

Enter the API key itself in the token field. Do not add the word `Bearer` unless the credential interface explicitly asks for the complete Authorization header.

Every student must create their own credential. Do not share one student's credential with the class.

#### JSON body

Use the following expression in the HTTP Request node's JSON body field:

```javascript
{{ JSON.stringify({
  model: "openai/gpt-oss-120b",
  messages: [
    {
      role: "system",
      content: "You are a helpful assistant that writes short, clear AI news digests."
    },
    {
      role: "user",
      content: "Write a short digest of these " +
        $json.total_articles +
        " AI news articles. For each, give the title, a one-line summary and the link.\n\n" +
        $json.articles.map(a =>
          a.sr_no + ". " + a.title + " - " + a.link
        ).join("\n")
    }
  ]
}) }}
```

If your n8n version displays the JSON body as a fixed JSON editor, switch the complete body field to **Expression** mode before pasting the expression.

The model ID must be available to your Groq account. If Groq reports that the model is unavailable, check the models currently listed in your Groq account and replace the model ID.

#### Important limitation of this version

The Python node sends article titles and URLs, not the full article text.

Therefore, Groq can create a short headline-based digest, but it cannot reliably summarise the complete content of an article merely from its URL. Full article summarisation requires an additional article-content extraction step before the Groq node.

---

## 4. Important: two Groq integration approaches

The supplied workflow export contains both:

- `HTTP Request1`
- `Basic LLM Chain` with `Groq Chat Model`

These are two different approaches.

For this student exercise, use **HTTP Request1 with Bearer Auth** because it is the approach used in the working workflow.

The Basic LLM Chain and Groq Chat Model are not connected to the main execution path in the supplied export. They are not required for this implementation. Do not configure both approaches for the same exercise.

---

## 5. Testing checklist

Run the workflow and check each node in order.

- [ ] Manual Trigger starts the workflow.
- [ ] HTTP Request retrieves the RSS feed.
- [ ] XML converts the response.
- [ ] Split Out produces separate article items.
- [ ] Edit Fields contains `title` and `link`.
- [ ] Filter keeps the intended AI-related articles.
- [ ] Remove Duplicates removes repeated links.
- [ ] Python Code node returns one item with `total_articles` and `articles`.
- [ ] Groq HTTP Request returns a response containing `choices`.
- [ ] The generated digest contains article headlines, summaries and links.

If a node fails, open its execution output and read the error before changing other nodes.

---

## 6. Common problems

| Problem | What to check |
|---|---|
| RSS request fails | Check the RSS URL and internet connection. |
| Split Out returns no items | Check the XML output and the `rss.channel.item` field path. |
| Filter returns no articles | Check case sensitivity and whether the feed contains `AI` in its titles. |
| Python returns an error | Check Python Native language and Run Once for All Items mode. |
| Python returns zero articles | Check the previous node's output. |
| Groq authentication fails | Check that the correct Bearer Auth credential is selected and that the API key is valid. |
| Groq reports an invalid model | Check model availability in your Groq account. |
| Groq returns a bad request | Check that the request body is valid JSON and that the body field is configured in Expression mode. |
| Groq summary is too vague | Remember that this version sends titles and URLs, not full article content. |

---

## 7. Final learning outcome

By completing this project, students will have built an RSS-based news automation and learned how to connect a Python data-processing step with an external AI API.

**The final email delivery stage is a separate extension.** Once the Groq response is working, add the email node and map the generated response into the email body.

### Security reminder

Never commit API keys, passwords, n8n credential exports, or private tokens to GitHub. Each student must use their own Groq API key in their own n8n credentials.
