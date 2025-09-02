import unittest
from parentnode import ParentNode
from leafnode import LeafNode


class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_missing_tag_raises(self):
        child = LeafNode("span", "x")
        with self.assertRaises(ValueError):
            ParentNode(None, [child]).to_html()

    def test_missing_children_raises(self):
        with self.assertRaises(ValueError):
            ParentNode("div", None).to_html()

    def test_empty_children_ok(self):
        parent = ParentNode("div", [])
        self.assertEqual(parent.to_html(), "<div></div>")

    def test_children_with_raw_text(self):
        parent = ParentNode("p", [LeafNode(None, "Raw text")])
        self.assertEqual(parent.to_html(), "<p>Raw text</p>")

    def test_props_rendered(self):
        parent = ParentNode("div", [LeafNode("span", "x")], props={"class": "c"})
        self.assertEqual(parent.to_html(), '<div class="c"><span>x</span></div>')


if __name__ == "__main__":
    unittest.main()
