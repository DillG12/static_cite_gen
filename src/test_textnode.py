import unittest

from textnode import TextNode, TextType
from funcs import text_node_to_html_node, split_nodes_delimiter, extract_markdown_images
from funcs import extract_markdown_links, split_nodes_image, split_nodes_link
from funcs import text_to_textnodes


class TestTextNode(unittest.TestCase):
    def test_img(self):
        node = TextNode("This is an image", TextType.IMAGE, "https://www.example_img.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(
            html_node.to_html(),
            '<img src="https://www.example_img.com" alt="This is an image"></img>'
        )
        
    def test_node_delimiter(self):
        node = TextNode("This is a _test_ node", TextType.TEXT)
        self.assertEqual(split_nodes_delimiter([node], "_", TextType.ITALIC), [
            TextNode("This is a ", TextType.TEXT),
            TextNode("test", TextType.ITALIC),
            TextNode(" node", TextType.TEXT)
        ])

        node2 = TextNode("This is a **test** node as well", TextType.TEXT)
        self.assertEqual(split_nodes_delimiter([node2], "**", TextType.BOLD), [
            TextNode("This is a ", TextType.TEXT),
            TextNode("test", TextType.BOLD),
            TextNode(" node as well", TextType.TEXT)
        ])

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertEqual([("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")], matches)

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_link(self):
        node = TextNode(
        "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
        TextType.TEXT,
    )
        new_nodes = split_nodes_link([node])
        self.assertEqual( [
        TextNode("This is text with a link ", TextType.TEXT),
        TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
        TextNode(" and ", TextType.TEXT),
        TextNode(
         "to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"
     )
 ], new_nodes)
        
        node2 = TextNode(
        "This is text with a different link [example](https://www.example.com) and [to youtube](https://www.youtube.com)",
        TextType.TEXT,
    )
        new_nodes1 = split_nodes_link([node, node2])
        self.assertEqual( [
        TextNode("This is text with a link ", TextType.TEXT),
        TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
        TextNode(" and ", TextType.TEXT),
        TextNode(
         "to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"
        ),
        TextNode("This is text with a different link " , TextType.TEXT),
        TextNode("example", TextType.LINK, "https://www.example.com"),
        TextNode(" and " , TextType.TEXT),
        TextNode("to youtube", TextType.LINK, "https://www.youtube.com")

 ], new_nodes1)
        
    def test_text_to_textnode(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        textnode = text_to_textnodes(text)
        self.assertEqual([
        TextNode("This is ", TextType.TEXT),
        TextNode("text", TextType.BOLD),
        TextNode(" with an ", TextType.TEXT),
        TextNode("italic", TextType.ITALIC),
        TextNode(" word and a ", TextType.TEXT),
        TextNode("code block", TextType.CODE),
        TextNode(" and an ", TextType.TEXT),
        TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
        TextNode(" and a ", TextType.TEXT),
        TextNode("link", TextType.LINK, "https://boot.dev"),
    ], textnode)


    



if __name__ == "__main__":
    unittest.main()