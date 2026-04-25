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


    def find(self, root, parent, value, depth=0):
        #find node with the requested value and return its parent node
        if not root:
            return None, depth
        
        if root.val == value:
            return parent, depth
        
        lparent, ldepth = self.find(root.left, root, value, depth+1)
        
        if lparent:
            return lparent, ldepth
        
        return self.find(root.right, root, value, depth+1)



    def are_cousins(self, root, x, y):
        # true if same depth and different parents
        parentx, depthx = self.find(root, None, x)
        parenty, depthy = self.find(root, None, y)


        return parentx != parenty and depthx == depthy

        
        

        

if __name__ == '__main__':
    tree = BinaryTree(1)
    # tree.add([2, 4, 7], ['L', 'L', 'L'])
    # tree.add([2, 4, 8], ['L', 'L', 'R'])
    # tree.add([2, 5, 9], ['L', 'R', 'R'])
    #tree.add([3, 6, 15], ['R', 'R', 'L'])
    tree.add([2, 4], ['L', 'R'])
    tree.add([3], ['R'])


    print(tree.are_cousins(tree.root, 2, 4))
    
        