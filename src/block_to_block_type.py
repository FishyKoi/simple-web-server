import re
from blocktype import BlockType

def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")
    
    # Heading: starts with 1-6 '#' followed by space
    if re.match(r"^#{1,6} ", lines[0]):
        return BlockType.HEADING

    # Code block: starts and ends with ```
    if lines[0].startswith("```") and lines[-1].endswith("```"):
        return BlockType.CODE_BLOCK

    # Quote block: every line starts with '>'
    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    # Unordered list: every line starts with '- '
    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    # Ordered list: every line starts with 'number. '
    if all(re.match(r"^\d+\. ", line) for line in lines):
        # Check numbering starts at 1 and increments by 1
        for i, line in enumerate(lines):
            if not line.startswith(f"{i+1}. "):
                return BlockType.PARAGRAPH
        return BlockType.ORDERED_LIST

    # Default: paragraph
    return BlockType.PARAGRAPH
