from enum import Enum
import re

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered list"
    ORDERED_LIST = "ordered list"


def block_to_block_type(block):
    pattern = r"\#{1,6} .+"
    if re.search(pattern, block):
        return BlockType.HEADING
    elif block.startswith("```") and block.endswith("```"):
        return BlockType.CODE
    ordered_list_pattern = re.compile(r'^\s*\d+\.\s+')
    for line in block.splitlines():
        if line.startswith(">"):
            return BlockType.QUOTE
        elif line.startswith("-"):
            return BlockType.UNORDERED_LIST
        elif ordered_list_pattern.match(line):
            return BlockType.ORDERED_LIST
        else:
            return BlockType.PARAGRAPH
    else:
        return BlockType.PARAGRAPH


def markdown_to_blocks(markdown):
    mrk_dwn_lst = []
    mrk_dwn = markdown.split("\n\n")
    for item in mrk_dwn:
        if item:
            new_item = item.strip()
            mrk_dwn_lst.append(new_item)
    #print(mrk_dwn_lst)
    return mrk_dwn_lst


    