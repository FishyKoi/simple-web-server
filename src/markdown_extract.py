import re

def extract_markdown_images(text):
    """
    Extract all markdown images: ![alt text](url)
    Returns list of tuples: (alt, url)
    """
    pattern = r'!\[([^\]]+)\]\(([^)]+)\)'
    matches = re.findall(pattern, text)
    return matches


def extract_markdown_links(text):
    """
    Extract all markdown links: [anchor text](url)
    Returns list of tuples: (anchor, url)
    """
    # Must not match images (which start with !)
    pattern = r'(?<!\!)\[([^\]]+)\]\(([^)]+)\)'
    matches = re.findall(pattern, text)
    return matches
