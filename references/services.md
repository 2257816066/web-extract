# Web Extraction Services Reference

## Service Comparison

| Service | URL Pattern | Best For | Limitations |
|---------|-------------|----------|-------------|
| markdown.new | `https://markdown.new/{url}` | General use, Cloudflare sites | May fail on non-Cloudflare sites |
| defuddle.md | `https://defuddle.md/{url}` | Alternative parsing | Similar to markdown.new |
| r.jina.ai | `https://r.jina.ai/{url}` | Articles, content extraction | Optimized for articles |
| Scrapling | Python library | Complex pages, JavaScript | Requires installation |

## Usage Examples

### markdown.new
```
Input:  https://example.com/blog/post
Output: https://markdown.new/https://example.com/blog/post
```

### defuddle.md
```
Input:  https://example.com/blog/post
Output: https://defuddle.md/https://example.com/blog/post
```

### r.jina.ai
```
Input:  https://example.com/blog/post
Output: https://r.jina.ai/https://example.com/blog/post
```

### Scrapling
```python
from scrapling import Fetcher
fetcher = Fetcher()
page = fetcher.get("https://example.com/blog/post")
print(page.text)      # Plain text
print(page.markdown)  # Markdown
print(page.html)      # Raw HTML
```

## Fallback Strategy

1. Try markdown.new first (fastest)
2. If fails, try defuddle.md
3. If fails, try r.jina.ai
4. If all fail, use Scrapling

## Common Issues

- **markdown.new fails**: Site not on Cloudflare
- **defuddle.md fails**: Parsing error
- **r.jina.ai fails**: Not an article page
- **Scrapling fails**: JavaScript-heavy site may need headless browser
