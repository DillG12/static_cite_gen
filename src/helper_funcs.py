from funcs import text_to_textnodes, text_node_to_html_node
from textnode import TextNode, TextType

def heading_tag(text):
    if not text.strip().startswith("#"):
        raise Exception("not a heading block")
    num_hashes = 0
    for char in text:
        if char == "#":
            num_hashes += 1

    heading_level = min(max(num_hashes,1), 6)
    return f"h{heading_level}"

def text_to_children(text):
    html_nodes = []
    if text == "":
        return TextNode("", TextType.TEXT)
    nodes = text_to_textnodes(text)
    for node in nodes:
        node = text_node_to_html_node(node)
        html_nodes.append(node)
    return html_nodes




