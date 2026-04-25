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


    def _tree_height(self, current):
        if not current:
            return -1
        
        return 1 + max(self._tree_height(current.right), self._tree_height(current.left))
        

    def tree_height(self):
        return self._tree_height(self.root)
    
    def _number(self, cur):
        if not cur:
            return 0
        
        return 1 + self._number(cur.left) + self._number(cur.right)
    
    def number_of_nodes(self):
        if not self.root:
            return False
        return self._number(self.root)
    
    
    def is_perfect(self):
        #number of nodes should equal pow(2, h+1) -1
        h = self.tree_height()
        n = self.number_of_nodes()
        return n == pow(2, h+1)-1
        

if __name__ == '__main__':
    tree = BinaryTree(1)
    assert tree.is_perfect()

    tree.add([2], ['L'])
    assert not tree.is_perfect()

    tree.add([3], ['R'])
    assert tree.is_perfect()

    tree.add([2, 4, 7], ['L', 'L', 'L'])
    tree.add([2, 4, 8], ['L', 'L', 'R'])
    tree.add([2, 5, 9], ['L', 'R', 'R'])
    tree.add([3, 6, 15], ['R', 'R', 'L'])
    assert not tree.is_perfect()

    tree.add([2, 5, 13], ['L', 'R', 'L'])
    tree.add([3, 6, 12], ['R', 'R', 'R'])
    tree.add([3, 14, 15], ['R', 'L', 'L'])
    tree.add([3, 14, 16], ['R', 'L', 'R'])
    print(tree.is_perfect())


    
        