from textnode import TextNode, TextType
from split_nodes import split_nodes_delimiter
from markdown_extract import extract_markdown_images, extract_markdown_links

def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.TEXT)]

    # Split inline code `code`
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)

    # Split bold **bold**
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)

    # Split italic _italic_
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)

    # Process images
    final_nodes = []
    for node in nodes:
        if node.text_type != TextType.TEXT:
            final_nodes.append(node)
            continue

        # Split by images
        matches = extract_markdown_images(node.text)
        if not matches:
            final_nodes.append(node)
        else:
            remaining_text = node.text
            for alt, url in matches:
                idx = remaining_text.find(f"![{alt}]({url})")
                if idx > 0:
                    final_nodes.append(TextNode(remaining_text[:idx], TextType.TEXT))
                final_nodes.append(TextNode(alt, TextType.IMAGE, url))
                remaining_text = remaining_text[idx + len(f"![{alt}]({url})"):]
            if remaining_text:
                final_nodes.append(TextNode(remaining_text, TextType.TEXT))

    nodes = final_nodes
    final_nodes = []

    # Process links
    for node in nodes:
        if node.text_type != TextType.TEXT:
            final_nodes.append(node)
            continue

        matches = extract_markdown_links(node.text)
        if not matches:
            final_nodes.append(node)
        else:
            remaining_text = node.text
            for anchor, url in matches:
                idx = remaining_text.find(f"[{anchor}]({url})")
                if idx > 0:
                    final_nodes.append(TextNode(remaining_text[:idx], TextType.TEXT))
                final_nodes.append(TextNode(anchor, TextType.LINK, url))
                remaining_text = remaining_text[idx + len(f"[{anchor}]({url})"):]
            if remaining_text:
                final_nodes.append(TextNode(remaining_text, TextType.TEXT))

    return final_nodes
