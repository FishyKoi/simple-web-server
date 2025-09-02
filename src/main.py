import os
import shutil
import re

# ---------------------------
# HTML Node Classes
# ---------------------------

class HTMLNode:
    def to_html(self):
        raise NotImplementedError("Subclasses must implement to_html")

class LeafNode(HTMLNode):
    def __init__(self, tag=None, value="", props=None):
        self.tag = tag
        self.value = value
        self.props = props or {}

    def to_html(self):
        if self.tag is None:
            return self.value
        props_str = " ".join(f'{k}="{v}"' for k, v in self.props.items())
        if props_str:
            return f"<{self.tag} {props_str}>{self.value}</{self.tag}>"
        return f"<{self.tag}>{self.value}</{self.tag}>"

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        if tag is None:
            raise ValueError("ParentNode must have a tag")
        if children is None:
            raise ValueError("ParentNode must have children")
        self.tag = tag
        self.children = children
        self.props = props or {}

    def to_html(self):
        inner_html = "".join(child.to_html() for child in self.children)
        props_str = " ".join(f'{k}="{v}"' for k, v in self.props.items())
        if props_str:
            return f"<{self.tag} {props_str}>{inner_html}</{self.tag}>"
        return f"<{self.tag}>{inner_html}</{self.tag}>"

# ---------------------------
# Markdown to HTML Helpers
# ---------------------------

def extract_title(markdown):
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError("No H1 title found in markdown")

def markdown_to_html_node(markdown):
    """
    Converts full markdown to a single ParentNode <div> containing children.
    Only basic support for headings, paragraphs, bold, italic, links, images, code blocks, lists, and blockquotes.
    """
    blocks = [b.strip() for b in markdown.split("\n\n") if b.strip()]
    children = []

    for block in blocks:
        # Code block
        if block.startswith("```") and block.endswith("```"):
            code_content = block[3:-3].strip("\n")
            code_node = LeafNode("code", code_content)
            pre_node = ParentNode("pre", [code_node])
            children.append(pre_node)
            continue

        # H1-H6 headings
        match = re.match(r"(#{1,6})\s+(.*)", block)
        if match:
            level = len(match.group(1))
            text = match.group(2)
            children.append(ParentNode(f"h{level}", [LeafNode(value=text)]))
            continue

        # Unordered list
        if all(line.strip().startswith("- ") for line in block.splitlines()):
            li_nodes = []
            for line in block.splitlines():
                content = line.strip()[2:]
                li_nodes.append(ParentNode("li", [LeafNode(value=content)]))
            ul_node = ParentNode("ul", li_nodes)
            children.append(ul_node)
            continue

        # Ordered list
        ol_match = [re.match(r"(\d+)\.\s+(.*)", l) for l in block.splitlines()]
        if all(ol_match):
            li_nodes = [ParentNode("li", [LeafNode(value=m.group(2)])) for m in ol_match]
            children.append(ParentNode("ol", li_nodes))
            continue

        # Blockquote
        if all(line.strip().startswith(">") for line in block.splitlines()):
            quote_lines = [LeafNode(value=line.lstrip("> ").strip()) for line in block.splitlines()]
            children.append(ParentNode("blockquote", quote_lines))
            continue

        # Paragraph
        children.append(ParentNode("p", [LeafNode(value=block)]))

    return ParentNode("div", children)

# ---------------------------
# File Utilities
# ---------------------------

def copy_static(src, dst):
    if os.path.exists(dst):
        shutil.rmtree(dst)
    os.makedirs(dst, exist_ok=True)

    for root, dirs, files in os.walk(src):
        rel_path = os.path.relpath(root, src)
        dest_dir = os.path.join(dst, rel_path) if rel_path != "." else dst
        os.makedirs(dest_dir, exist_ok=True)
        for file in files:
            src_file = os.path.join(root, file)
            dest_file = os.path.join(dest_dir, file)
            shutil.copy(src_file, dest_file)
            print(f"Copied {src_file} -> {dest_file}")

def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path, "r", encoding="utf-8") as f:
        markdown = f.read()
    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()
    content_html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    full_html = template.replace("{{ Title }}", title).replace("{{ Content }}", content_html)
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(full_html)

# ---------------------------
# Main
# ---------------------------

if __name__ == "__main__":
    # Copy static files
    copy_static("static", "public")

    # Generate main page
    generate_page("content/index.md", "template.html", "public/index.html")
