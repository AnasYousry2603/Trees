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


    def _left_tree_boundary(self, cur):
        if not cur:
            return
        
        print(cur.val, end=' ')

        if cur.left and cur.right:
            self._left_tree_boundary(cur.left)
        
        else:
            self._left_tree_boundary(cur.left)
            self._left_tree_boundary(cur.right)

    def left_tree_boundary(self):
        # look at the tree as if you are standing on the left side
        # then print all of the left side

        return self._left_tree_boundary(self.root)
    

    
    # Another Solution
    # Which is to finish the left and don't go right
    # except if there is no left

    """
    def _traverse_left_boundry(self, current):
        if not current:
            return []

        if current.left:
            ans = self._traverse_left_boundry(current.left)
        else:   # Go o the right IFF no left
            ans = self._traverse_left_boundry(current.right)

        ans.append(current.val)
        return ans

    def traverse_left_boundry(self):    # O(n) time
        res = self._traverse_left_boundry(self.root)
        return res[::-1]    # list is reversed

    """
        


def test1():
    tree = BinaryTree(1)
    tree.add([2, 4, 7], ['L', 'L', 'L'])
    tree.add([2, 4, 8], ['L', 'L', 'R'])
    tree.add([2, 5, 9], ['L', 'R', 'R'])
    tree.add([3, 6, 10], ['R', 'R', 'L'])

    tree.left_tree_boundary()
    #1, 2, 4, 7
    print()

def test2():
    tree = BinaryTree(1)

    tree.add([2, 4, 5, 6, 7, 9, 11], ['L', 'L', 'R', 'R', 'L', 'L', 'R'])
    tree.add([2, 4, 5, 6, 8], ['L', 'L', 'R', 'R', 'R'])
    tree.add([2, 4, 5, 6, 7, 10], ['L', 'L', 'R', 'R', 'L', 'R'])
    tree.add([3], ['R'])

    tree.left_tree_boundary()
    #== '1, 2, 4, 5, 6, 7, 9, 11 '

if __name__ == '__main__':
    test1()
    test2()


    