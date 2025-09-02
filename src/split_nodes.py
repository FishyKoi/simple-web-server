from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []

    for node in old_nodes:
        # Only split TEXT nodes
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        text = node.text
        parts = text.split(delimiter)

        # If no delimiter found, keep as is
        if len(parts) == 1:
            new_nodes.append(node)
            continue

        # If odd number of delimiters → unmatched
        if len(parts) % 2 == 0:
            raise ValueError(f"Unmatched delimiter: {delimiter} in text '{text}'")

        # Alternate between TEXT and the new text_type
        for i, part in enumerate(parts):
            if part == "":
                continue
            if i % 2 == 0:  # even index = normal text
                new_nodes.append(TextNode(part, TextType.TEXT))
            else:  # odd index = inside delimiters
                new_nodes.append(TextNode(part, text_type))

    return new_nodes
