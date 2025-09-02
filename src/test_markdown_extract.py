import unittest
from markdown_extract import extract_markdown_images, extract_markdown_links

class TestMarkdownExtract(unittest.TestCase):
    def test_extract_markdown_images(self):
        text = "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        matches = extract_markdown_images(text)
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_multiple_images(self):
        text = "![img1](url1) and ![img2](url2)"
        matches = extract_markdown_images(text)
        self.assertListEqual([("img1", "url1"), ("img2", "url2")], matches)

    def test_extract_markdown_links(self):
        text = "This has [link1](https://a.com) and [link2](https://b.com)"
        matches = extract_markdown_links(text)
        self.assertListEqual(
            [("link1", "https://a.com"), ("link2", "https://b.com")],
            matches,
        )

    def test_links_do_not_match_images(self):
        text = "![image](url) and [link](url)"
        img_matches = extract_markdown_images(text)
        link_matches = extract_markdown_links(text)
        self.assertListEqual([("image", "url")], img_matches)
        self.assertListEqual([("link", "url")], link_matches)

    def test_no_matches(self):
        self.assertListEqual(extract_markdown_images("no images here"), [])
        self.assertListEqual(extract_markdown_links("no links here"), [])

if __name__ == "__main__":
    unittest.main()
