---
name: web-extract
description: Extract readable content from web pages using multiple fallback services. Use when Claude needs to fetch and extract content from URLs, web pages, articles, or any online content. Supports markdown conversion via Cloudflare (markdown.new), defuddle.md, r.jina.ai, and Scrapling as fallback.
---

# Web Extract

Extract clean, readable content from any web page using multiple fallback services.

## Quick Start

When given a URL, try these services in order:

### 1. markdown.new/ (Cloudflare)
Prefix any URL with `markdown.new/` to get markdown version:

```
https://markdown.new/https://example.com/article
```

**Best for:** Most websites, especially those using Cloudflare

### 2. defuddle.md/
If markdown.new fails, try defuddle.md:

```
https://defuddle.md/https://example.com/article
```

**Best for:** Non-Cloudflare sites, alternative parsing

### 3. r.jina.ai/
If both above fail, use r.jina.ai:

```
https://r.jina.ai/https://example.com/article
```

**Best for:** Article extraction, content summarization

### 4. Scrapling (Final Fallback)
If all services fail, use Scrapling:

```bash
# Install if needed
pip install scrapling

# Extract content
python3 -c "
from scrapling import Fetcher
fetcher = Fetcher()
page = fetcher.get('https://example.com/article')
print(page.text)
"
```

## Workflow

1. **Try markdown.new first** - Fastest, best formatting
2. **Fallback to defuddle.md** - Alternative parser
3. **Try r.jina.ai** - Good for articles
4. **Use Scrapling** - When services fail or for complex pages

## Examples

### Example 1: Extract Article
```
User: "Get the content from https://example.com/blog/post"

Try: https://markdown.new/https://example.com/blog/post
```

### Example 2: Multiple Fallbacks
```
User: "Extract https://site.com/page"

1. Try: https://markdown.new/https://site.com/page
2. If fails, try: https://defuddle.md/https://site.com/page
3. If fails, try: https://r.jina.ai/https://site.com/page
4. If all fail, use Scrapling
```

## Resources

### scripts/
- `extract.py` - Python script for Scrapling extraction

### references/
- `services.md` - Detailed service documentation and limitations
