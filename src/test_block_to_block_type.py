import unittest
from blocktype import BlockType
from block_to_block_type import block_to_block_type

class TestBlockToBlockType(unittest.TestCase):
    def test_heading(self):
        self.assertEqual(block_to_block_type("# Heading 1"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("### Subheading"), BlockType.HEADING)

    def test_code_block(self):
        code = "```\nprint('hello')\n```"
        self.assertEqual(block_to_block_type(code), BlockType.CODE_BLOCK)

    def test_quote(self):
        quote = "> This is a quote\n> Another line"
        self.assertEqual(block_to_block_type(quote), BlockType.QUOTE)

    def test_unordered_list(self):
        ul = "- Item 1\n- Item 2\n- Item 3"
        self.assertEqual(block_to_block_type(ul), BlockType.UNORDERED_LIST)

    def test_ordered_list(self):
        ol = "1. First\n2. Second\n3. Third"
        self.assertEqual(block_to_block_type(ol), BlockType.ORDERED_LIST)

    def test_ordered_list_wrong_numbering(self):
        ol = "1. First\n3. Second"
        self.assertEqual(block_to_block_type(ol), BlockType.PARAGRAPH)

    def test_paragraph(self):
        para = "This is a normal paragraph with text."
        self.assertEqual(block_to_block_type(para), BlockType.PARAGRAPH)

    def test_mixed_list_paragraph(self):
        mixed = "1. One\n- Two"
        self.assertEqual(block_to_block_type(mixed), BlockType.PARAGRAPH)

if __name__ == "__main__":
    unittest.main()
