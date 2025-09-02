from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        """
        tag and children are required (children should be a list of HTMLNode instances).
        props is optional.
        """
        # call HTMLNode constructor: value is always None for ParentNode
        super().__init__(tag=tag, value=None, children=children, props=props)

    def to_html(self):
        # If the object doesn't have a tag, raise
        if self.tag is None:
            raise ValueError("ParentNode must have a tag")

        # If children is a missing value (None), raise a different ValueError
        if self.children is None:
            raise ValueError("ParentNode must have children")

        # Render children by recursively calling to_html on each child
        children_html = "".join(child.to_html() for child in self.children)

        # Include props (props_to_html returns leading space when props present)
        props_str = self.props_to_html()

        return f"<{self.tag}{props_str}>{children_html}</{self.tag}>"
