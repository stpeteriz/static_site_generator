import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    
    ## Case 1
    def test_case1_equal_nodes(self):
        node1 = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node1, node2)
    ## Case 2
    def test_case2_different_type(self):
        node1 = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node1, node2)
    ## Case 3
    def test_case3_different_url(self):
        node1= TextNode("This is a link", TextType.LINK, "https://example.com")
        node2 = TextNode("This is a link", TextType.LINK, "https://different.com")
        self.assertNotEqual(node1, node2)
    ## Case 4
    def test_case4_same_url(self):
        node1= TextNode("This is a link", TextType.LINK, "https://example.com")
        node2 = TextNode("This is a link", TextType.LINK, "https://example.com")
        self.assertEqual(node1, node2)
    ## Case 5
    def test_case5_different_text(self):
        node1 = TextNode("This is an image", TextType.IMAGE)
        node2 = TextNode("This is a link", TextType.LINK, "https://example.com")
        self.assertNotEqual(node1, node2)

if __name__ == "__main__":
    unittest.main()