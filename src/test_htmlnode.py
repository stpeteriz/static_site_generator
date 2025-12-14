import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    ## Case 1
    def test_props_none(self):
        node = HTMLNode(tag="p", value="Hello")
        self.assertEqual(node.props_to_html(), "")
    ## Case 2
    def test_props_single(self):
        node = HTMLNode(tag="a", value="Link", props={"href": "https://example.com"})
        self.assertEqual(node.props_to_html(), ' href="https://example.com"')
    ## Case 3
    def test_props_multiple(self):
        node = HTMLNode(tag="img", props={"src": "image.png", "alt": "An image"})
        self.assertEqual(node.props_to_html(), ' src="image.png" alt="An image"')
    ## Case 4
    def test_props_empty_dict(self):
        node = HTMLNode(tag="div", props={})
        self.assertEqual(node.props_to_html(), "")
    


if __name__ == "__main__":
    unittest.main()