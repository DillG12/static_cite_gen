import unittest
from htmlnode import HTMLNode
from htmlnode import LeafNode
from htmlnode import ParentNode

class TestHTMLNode(unittest.TestCase):

    def test_empty_node(self):
        node = HTMLNode()
        self.assertEqual(node.tag, None)
        self.assertEqual(node.value, None)
        self.assertEqual(node.children, [])
        self.assertEqual(node.props, {})

    def test_node_with_values(self):
        node = HTMLNode(tag="div", value="Hello, World!", children=[], props={"class": "greeting"})
        self.assertEqual(node.tag, "div")
        self.assertEqual(node.value, "Hello, World!")
        self.assertEqual(node.children, [])
        self.assertEqual(node.props, {"class": "greeting"})

    def test_props_to_html(self):
        node = HTMLNode(props={"class": "greeting", "id": "main"})
        self.assertEqual(node.props_to_html(), ' class="greeting" id="main"')

    def test_repr(self):
        node = HTMLNode(tag="div", value="Hello, World!", children=[], props={"class": "greeting"})
        self.assertEqual(repr(node), 'HTMLNode(tag=div, value=Hello, World!, children=[], props={\'class\': \'greeting\'})')

    def test_leaf_node(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
        leaf = LeafNode(tag="br", value="Line Break", props={"class": "line-break"})
        self.assertEqual(leaf.tag, "br")
        self.assertEqual(leaf.value, "Line Break")
        self.assertEqual(leaf.props, {"class": "line-break"})
        self.assertEqual(leaf.to_html(), '<br class="line-break">Line Break</br>')

    def test_parent_node(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
    def test_multiple_children(self):
        child_node1 = LeafNode("span", "child")
        child_node2 = LeafNode("span", "child2")
        parent_node = ParentNode("div", [child_node1, child_node2])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span><span>child2</span></div>")

    
        parent_node = ParentNode("div", [])
        with self.assertRaises(ValueError) as cm:
            parent_node.to_html()
        self.assertEqual(str(cm.exception), "No children in node")


if __name__ == "__main__":
    unittest.main()