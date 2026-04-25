class Node:
    def __init__(self, data=None, left=None, right=None):
        self.val = data
        self.left = left
        self.right = right
        
    
class BinaryTree:
    def __init__(self, value):
        self.root = Node(value)

    def BT_construction(self, preorder, inorder):   # O(n^2) time, O(n) memory
        """
        Given two integer lists preorder and inorder of unique values where
        preorder is the preorder traversal of a binary tree and inorder is the inorder
        traversal of the same tree, construct and return the binary tree.
        """
        # do it recursively
        if not inorder:
            return None
        
        root = Node(preorder.pop(0))
        pos = inorder.index(root.val)

        root.left = self.BT_construction(preorder[1, pos+1], inorder[:pos])
        root.right = self.BT_construction(preorder[pos+1:], inorder[pos+1:])


        return root


if __name__ == "__main__":
    tree = BinaryTree(1)
    # tree.add([2, 4, 8], ['L', 'L', 'L'])
    # tree.add([2, 4, 9], ['L', 'L', 'R'])
    # tree.add([2, 5, 10], ['L', 'R', 'L'])
    # tree.add([2, 5, 11], ['L', 'R', 'R'])

    # tree.add([3, 6, 12], ['R', 'L', 'L'])
    # tree.add([3, 6, 13], ['R', 'L', 'R'])
    # tree.add([3, 7, 14], ['R', 'R', 'L'])
    # tree.add([3, 7, 15], ['R', 'R', 'R'])


    print(tree.BT_construction([1, 2, 4, 7, 8, 5, 9, 3, 6, 10], [7, 4, 8, 2, 5, 9, 1, 3, 10, 6]))
