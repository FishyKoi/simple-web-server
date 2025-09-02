import unittest

from textnode import TextNode, TextType

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node1 = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node1, node2)

    def test_not_eq_different_text(self):
        node1 = TextNode("Hello", TextType.TEXT)
        node2 = TextNode("Goodbye", TextType.TEXT)
        self.assertNotEqual(node1, node2)

    def test_not_eq_different_type(self):
        node1 = TextNode("Same text", TextType.TEXT)
        node2 = TextNode("Same text", TextType.BOLD)
        self.assertNotEqual(node1, node2)

    def test_eq_with_url(self):
        node1 = TextNode("A link", TextType.LINK, "https://example.com")
        node2 = TextNode("A link", TextType.LINK, "https://example.com")
        self.assertEqual(node1, node2)

    def test_not_eq_different_url(self):
        node1 = TextNode("A link", TextType.LINK, "https://example.com")
        node2 = TextNode("A link", TextType.LINK, "https://different.com")
        self.assertNotEqual(node1, node2)


if __name__ == "__main__":
    unittest.main()