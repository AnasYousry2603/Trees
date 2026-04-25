class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    

class BinaryTree:
    def __init__(self, root):
        self.root = Node(root)
    
    def print_inorder(self):
        def inorder(current):
            if not current:
                return
            
            inorder(current.left)
            print(current.val, end=' ')
            inorder(current.right)
        inorder(self.root)
            
    def add(self, value_lst, direction_lst):
        assert len(value_lst) == len(direction_lst)
        
        current = self.root
        for i, val in enumerate(value_lst):
            if direction_lst[i] == 'L':
                if not current.left:
                    current.left = Node(value_lst[i])
                else:
                    assert current.left.val == value_lst[i]
                current = current.left

            else:
                if not current.right:
                    current.right = Node(value_lst[i])
                else:
                    assert current.right.val == value_lst[i]
                current = current.right


class Solution:
    # find the longest path between any 2 nodes
        # Simply:
        # Just find the longest path possible
        # Maybe we can find the longest height on the left 
        # Then find on the right
        # then sum

        # as if we are finding the heights of the left and right subtrees
    def diameter_of_binary_tree(self, root):
        self.diameter = 0
        self.height(root)
        return self.diameter
    


    def height(self, cur):
        if not cur:
            return 0
        
        lheight = self.height(cur.left)
        rheight = self.height(cur.right)
        
        self.diameter = max(self.diameter, lheight + rheight)

        return 1 + max(lheight, rheight)


        

        

    

    
        
if __name__ == '__main__':
    tree = BinaryTree(1)
    tree.add([2, 4, 7], ['L', 'L', 'L'])
    tree.add([2, 4, 8], ['L', 'L', 'R'])
    tree.add([2, 5, 9], ['L', 'R', 'R'])
    tree.add([3, 6, 10], ['R', 'R', 'L'])

    
    sol = Solution()
    assert sol.diameter_of_binary_tree(tree.root) == 6
