from htmlnode import HTMLNOde, LeafNode, ParentNode
from textnode import TextType, TextNode


def text_node_to_html_node(text_node):
    if not isinstance(text_node.text_type, TextType):
        raise Exception("Text type doesn't match types list")
    
    if text_node.text_type.value == "text":
        return LeafNode(tag = None, value = text_node.text)
    
    if text_node.text_type.value == "bold":
        return LeafNode(tag = "b", value = text_node.text)
    
    if text_node.text_type.value == "italic":
        return LeafNode(tag = "i", value = text_node.text)
    
    if text_node.text_type.value == "code":
        return LeafNode(tag = "code", value = text_node.text)
    
    if text_node.text_type.value == "link":
        return LeafNode(tag = "a", value = text_node.text, props = {"href": text_node.url})
    
    if text_node.text_type.value == "image":
        return LeafNode(tag = "img", value = "", props = {"src": text_node.url, "alt": text_node.text})
    

