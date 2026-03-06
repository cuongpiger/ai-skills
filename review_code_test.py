"""
Mock implementation of a Binary Tree data structure
"""


class TreeNode:
    """Node class for binary tree"""
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinaryTree:
    """Binary Tree implementation with common operations"""
    
    def __init__(self):
        self.root = None
    
    def insert(self, value):
        """Insert a value into the binary tree"""
        if self.root is None:
            self.root = TreeNode(value)
        else:
            self._insert_recursive(self.root, value)
    
    def _insert_recursive(self, node, value):
        """Helper method to insert recursively"""
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self._insert_recursive(node.left, value)
        else:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self._insert_recursive(node.right, value)
    
    def search(self, value):
        """Search for a value in the binary tree"""
        return self._search_recursive(self.root, value)
    
    def _search_recursive(self, node, value):
        """Helper method to search recursively"""
        if node is None:
            return False
        
        if node.value == value:
            return True
        elif value < node.value:
            return self._search_recursive(node.left, value)
        else:
            return self._search_recursive(node.right, value)
    
    def inorder_traversal(self):
        """In-order traversal (left, root, right)"""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        """Helper method for in-order traversal"""
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.value)
            self._inorder_recursive(node.right, result)
    
    def preorder_traversal(self):
        """Pre-order traversal (root, left, right)"""
        result = []
        self._preorder_recursive(self.root, result)
        return result
    
    def _preorder_recursive(self, node, result):
        """Helper method for pre-order traversal"""
        if node is not None:
            result.append(node.value)
            self._preorder_recursive(node.left, result)
            self._preorder_recursive(node.right, result)
    
    def postorder_traversal(self):
        """Post-order traversal (left, right, root)"""
        result = []
        self._postorder_recursive(self.root, result)
        return result
    
    def _postorder_recursive(self, node, result):
        """Helper method for post-order traversal"""
        if node is not None:
            self._postorder_recursive(node.left, result)
            self._postorder_recursive(node.right, result)
            result.append(node.value)
    
    def height(self):
        """Calculate the height of the tree"""
        return self._height_recursive(self.root)
    
    def _height_recursive(self, node):
        """Helper method to calculate height"""
        if node is None:
            return -1
        
        left_height = self._height_recursive(node.left)
        right_height = self._height_recursive(node.right)
        
        return 1 + max(left_height, right_height)
    
    def is_balanced(self):
        """Check if the tree is balanced"""
        return self._is_balanced_recursive(self.root)[0]
    
    def _is_balanced_recursive(self, node):
        """Helper method to check if tree is balanced"""
        if node is None:
            return True, -1
        
        left_balanced, left_height = self._is_balanced_recursive(node.left)
        right_balanced, right_height = self._is_balanced_recursive(node.right)
        
        is_balanced = left_balanced and right_balanced and abs(left_height - right_height) <= 1
        height = 1 + max(left_height, right_height)
        
        return is_balanced, height


# Test the binary tree implementation
if __name__ == "__main__":
    tree = BinaryTree()
    values = [50, 30, 70, 20, 40, 60, 80]
    
    # Insert values
    for value in values:
        tree.insert(value)
    
    # Test search
    print(f"Search 40: {tree.search(40)}")  # True
    print(f"Search 100: {tree.search(100)}")  # False
    
    # Test traversals
    print(f"In-order: {tree.inorder_traversal()}")  # [20, 30, 40, 50, 60, 70, 80]
    print(f"Pre-order: {tree.preorder_traversal()}")  # [50, 30, 20, 40, 70, 60, 80]
    print(f"Post-order: {tree.postorder_traversal()}")  # [20, 40, 30, 60, 80, 70, 50]
    
    # Test height and balance
    print(f"Height: {tree.height()}")  # 2
    print(f"Is balanced: {tree.is_balanced()}")  # True
