#!/usr/bin/env python3
"""
Web content extraction using Scrapling
Fallback when markdown services fail
"""

import sys
import argparse

try:
    from scrapling import Fetcher
except ImportError:
    print("Error: scrapling not installed. Install with: pip install scrapling")
    sys.exit(1)


def extract_url(url: str, output_format: str = "text") -> str:
    """Extract content from URL using Scrapling"""
    fetcher = Fetcher()
    page = fetcher.get(url)
    
    if output_format == "markdown":
        return page.markdown
    elif output_format == "html":
        return page.html
    else:
        return page.text


def main():
    parser = argparse.ArgumentParser(description="Extract web page content")
    parser.add_argument("url", help="URL to extract")
    parser.add_argument("-f", "--format", choices=["text", "markdown", "html"], 
                        default="text", help="Output format")
    parser.add_argument("-o", "--output", help="Output file (default: stdout)")
    
    args = parser.parse_args()
    
    try:
        content = extract_url(args.url, args.format)
        
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Content saved to {args.output}")
        else:
            print(content)
            
    except Exception as e:
        print(f"Error extracting {args.url}: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
