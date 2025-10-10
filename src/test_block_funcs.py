import unittest
from block_funcs import markdown_to_blocks, block_to_block_type, BlockType
from html_funcs import markdown_to_html_node
from main import extract_title

class TestTextNode(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_block_to_blocktype(self):
        block = """1. This is an item in a list
2. This is also an item in a list
3. This list is ordered"""
        self.assertEqual(BlockType.ORDERED_LIST, block_to_block_type(block))

        block2 = """-This is an unordered list
-Here's another element in the list
-And another"""
        self.assertEqual(BlockType.UNORDERED_LIST, block_to_block_type(block2))


        block3 = "```This is a block of code```"
        self.assertEqual(BlockType.CODE, block_to_block_type(block3))

        block4 = "# This is a heading"
        block5 = "### This is a heading"
        block6 = "###### This is a heading"

        self.assertEqual(BlockType.HEADING, block_to_block_type(block4))
        self.assertEqual(BlockType.HEADING, block_to_block_type(block5))
        self.assertEqual(BlockType.HEADING, block_to_block_type(block6))

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
        "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
    )

    def test_codeblock(self):
        md = """
    ```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_ordered_lists(self):
        md = """
1. This is an ordered list
2. This has **bolded** and _italic_ words in it
3. This has a [link](https://www.example.com)
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html, 
            '<div><ol><li>This is an ordered list</li><li>This has <b>bolded</b> and <i>italic</i> words in it</li><li>This has a <a href="https://www.example.com">link</a></li></ol></div>',
        )
            
    def test_extract_header(self):
        md = """
This is just a paragraph not a header.

# This is the header h1

1. This is an ordered list
2. Continued
"""
        self.assertEqual(extract_title(md), "This is the header h1")

if __name__ == "__main__":
    unittest.main()
        