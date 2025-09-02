def markdown_to_blocks(markdown: str):
    """
    Split a raw markdown string into "blocks" separated by double newlines (\n\n).
    Strips leading/trailing whitespace and ignores empty blocks.
    """
    # Split by double newline
    raw_blocks = markdown.split("\n\n")

    # Strip each block and filter out empty blocks
    blocks = [block.strip() for block in raw_blocks if block.strip()]

    return blocks
