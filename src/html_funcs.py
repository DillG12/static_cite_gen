from htmlnode import *
from textnode import *
from funcs import *
from block_funcs import *
from helper_funcs import *
import re

def markdown_to_html_node(markdown):
    block_nodes = []
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        bt = block_to_block_type(block) 
        if bt == BlockType.PARAGRAPH:
            lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
            text = " ".join(lines)
            block_nodes.append(ParentNode(tag = "p", children = text_to_children(text)))
        if bt == BlockType.HEADING:
            ht = heading_tag(block)
            clean = re.sub(r"^#{1,6}\s?", "", block).strip()
            if not clean:
                continue
            block_nodes.append(ParentNode(tag = ht, children = text_to_children(clean)))
        if bt == BlockType.QUOTE:
            clean_lines = []
            for line in block.splitlines():
                clean = re.sub(r"^\s*>\s?", "", line).strip()
                if not clean:
                    continue
                clean_lines.append(clean)
            block_nodes.append(ParentNode(tag = "blockquote", children = text_to_children("\n".join(clean_lines))))
        if bt == BlockType.UNORDERED_LIST:
            lines = []
            for line in block.splitlines():
                clean = re.sub(r"^\s*([-*])\s+", "", line).strip()
                if not clean:
                    continue
                lines.append(ParentNode(tag = "li", children = text_to_children(clean)))
            block_nodes.append(ParentNode(tag = "ul", children = lines))
        if bt == BlockType.ORDERED_LIST:
            lines = []
            for line in block.splitlines():
                # python
                clean = re.sub(r"^\s*\d+\.\s+", "", line).strip()
                if not clean:
                    continue
                lines.append(ParentNode(tag = "li", children = text_to_children(clean)))
            block_nodes.append(ParentNode(tag = "ol", children = lines))
        if bt == BlockType.CODE:
            lines = block.splitlines()
            if lines and lines[0].strip().startswith("```"):
                lines = lines[1:]
            if lines and lines[-1].strip().startswith("```"):
                lines = lines[:-1]
                # Remove common leading indent
            content_lines = [ln for ln in lines]
            non_empty = [ln for ln in content_lines if ln.strip()]
            if non_empty:
                import os
                # compute minimal leading spaces across non-empty lines
                indents = [len(re.match(r"^[ \t]*", ln).group(0)) for ln in non_empty]
                min_indent = min(indents)
                content_lines = [ln[min_indent:] if len(ln) >= min_indent else ln for ln in content_lines]

            code_text = "\n".join(content_lines)
            if not code_text.endswith("\n"):
                code_text += "\n"
            code_node = text_node_to_html_node(TextNode(code_text, TextType.CODE))
            block_nodes.append(ParentNode(tag = "pre", children = [code_node]))
    parent = ParentNode(tag = "div", children = block_nodes)
    #print(parent)
    return parent
    
    
        





