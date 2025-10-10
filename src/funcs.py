from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import TextType, TextNode
import re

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
    

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
        else:
            sep_node = node.text.split(delimiter)
            if len(sep_node) % 2 == 0:
                raise Exception("Invalid markdown syntax")
            for index, value in enumerate(sep_node):
                if value != "":
                    if index % 2 == 1:
                        special_nodes = TextNode(value, text_type)
                        new_nodes.append(special_nodes)
                    else:
                        nodes = TextNode(value, TextType.TEXT)
                        new_nodes.append(nodes)
    #print(new_nodes)
    return new_nodes



def extract_markdown_images(text):
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def extract_markdown_links(text):
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches


def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        images = extract_markdown_images(node.text)
        if not images:
            new_nodes.append(node)
            continue
        remaining = node.text
        for alt, link in images:
            before, after = remaining.split(f"![{alt}]({link})", 1)
            if before:
                new_nodes.append(TextNode(before, TextType.TEXT))
            new_nodes.append(TextNode(alt, TextType.IMAGE, link))
            remaining = after
        if remaining:
            new_nodes.append(TextNode(remaining, TextType.TEXT))
    #print(new_nodes)
    return new_nodes




def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        links = extract_markdown_links(node.text)
        if not links:
            new_nodes.append(node)
            continue
        remaining = node.text
        for alt, link in links:
            before, after = remaining.split(f"[{alt}]({link})", 1)
            if before:
                new_nodes.append(TextNode(before, TextType.TEXT))
            new_nodes.append(TextNode(alt, TextType.LINK, link))
            remaining = after
        if remaining:
            new_nodes.append(TextNode(remaining, TextType.TEXT))
    #print(new_nodes)
    return new_nodes

def text_to_textnodes(text):
    nodes = []
    nodes.append(TextNode(text, TextType.TEXT))
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    #print(nodes)
    return nodes
    




                






    
