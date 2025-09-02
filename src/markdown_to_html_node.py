from htmlnode import HTMLNode
from textnode import TextNode, TextType
from markdown_to_blocks import markdown_to_blocks
from block_to_block_type import block_to_block_type
from blocktype import BlockType
from text_to_textnodes import text_to_textnodes

# -----------------------------
# LeafNode class
# -----------------------------
class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag=tag, value=value, children=None, props=props)

    def to_html(self):
        if self.value is None:
            raise ValueError("LeafNode must have a value")
        if self.tag is None:
            return self.value
        props_str = ""
        if self.props:
            props_str = "".join(f' {k}="{v}"' for k, v in self.props.items())
        return f"<{self.tag}{props_str}>{self.value}</{self.tag}>"

# -----------------------------
# ParentNode class
# -----------------------------
class ParentNode(HTMLNode):
    def __init__(self, tag, children=None, props=None):
        super().__init__(tag=tag, value=None, children=children, props=props)

    def to_html(self):
        if not self.tag:
            raise ValueError("ParentNode must have a tag")
        if self.children is None:
            raise ValueError("ParentNode must have children")
        props_str = ""
        if self.props:
            props_str = "".join(f' {k}="{v}"' for k, v in self.props.items())
        children_html = "".join(child.to_html() for child in self.children)
        return f"<{self.tag}{props_str}>{children_html}</{self.tag}>"

# -----------------------------
# Convert TextNode to LeafNode
# -----------------------------
def text_node_to_html_node(text_node):
    if text_node.text_type == TextType.TEXT:
        return LeafNode(None, text_node.text)
    elif text_node.text_type == TextType.BOLD:
        return LeafNode("b", text_node.text)
    elif text_node.text_type == TextType.ITALIC:
        return LeafNode("i", text_node.text)
    elif text_node.text_type == TextType.CODE:
        return LeafNode("code", text_node.text)
    elif text_node.text_type == TextType.LINK:
        return LeafNode("a", text_node.text, props={"href": text_node.url})
    elif text_node.text_type == TextType.IMAGE:
        return LeafNode("img", "", props={"src": text_node.url, "alt": text_node.text})
    else:
        raise ValueError(f"Unsupported TextType: {text_node.text_type}")

# -----------------------------
# Convert inline markdown text to HTMLNodes
# -----------------------------
def text_to_children(text: str):
    text_nodes = text_to_textnodes(text)
    return [text_node_to_html_node(tn) for tn in text_nodes]

# -----------------------------
# Main function: convert full markdown to HTMLNode
# -----------------------------
def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    block_nodes = []

    for block in blocks:
        block_type = block_to_block_type(block)

        # Paragraph
        if block_type == BlockType.PARAGRAPH:
            clean_block = " ".join(line.strip() for line in block.split("\n"))
            children = text_to_children(clean_block)
            block_node = ParentNode("p", children)

        # Heading
        elif block_type == BlockType.HEADING:
            first_line = block.split("\n")[0]
            level = len(first_line) - len(first_line.lstrip("#"))
            tag = f"h{level}"
            content = first_line[level:].strip()
            children = text_to_children(content)
            block_node = ParentNode(tag, children)

        # Code block
        elif block_type == BlockType.CODE_BLOCK:
            code_lines = block.split("\n")
            if code_lines[0].startswith("```"):
                code_lines = code_lines[1:]
            if code_lines and code_lines[-1].endswith("```"):
                code_lines = code_lines[:-1]
            code_text = "\n".join(code_lines) + "\n"  # preserve trailing newline
            block_node = ParentNode("pre", [LeafNode("code", code_text)])

        # Quote
        elif block_type == BlockType.QUOTE:
            lines = [line.lstrip("> ").rstrip() for line in block.split("\n")]
            children = []
            for i, line in enumerate(lines):
                children.extend(text_to_children(line))
                if i != len(lines) - 1:
                    children.append(LeafNode(None, "\n"))
            block_node = ParentNode("blockquote", children)

        # Unordered list
        elif block_type == BlockType.UNORDERED_LIST:
            lines = [line[2:].strip() for line in block.split("\n")]
            li_nodes = [ParentNode("li", text_to_children(line)) for line in lines]
            block_node = ParentNode("ul", li_nodes)

        # Ordered list
        elif block_type == BlockType.ORDERED_LIST:
            lines = [line.split(". ", 1)[1].strip() for line in block.split("\n")]
            li_nodes = [ParentNode("li", text_to_children(line)) for line in lines]
            block_node = ParentNode("ol", li_nodes)

        # Fallback paragraph
        else:
            clean_block = " ".join(line.strip() for line in block.split("\n"))
            children = text_to_children(clean_block)
            block_node = ParentNode("p", children)

        block_nodes.append(block_node)

    # Wrap all block nodes in a parent div
    parent = ParentNode("div", block_nodes)
    return parent
