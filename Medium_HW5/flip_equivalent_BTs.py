class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BinaryTree:
    def __init__(self, value):
        self.root = Node(value)

    def parenthesize(self):
        def _cur_parenthesis(current):
            repr = '(' + str(current.val)

            if current.left:
                repr += _cur_parenthesis(current.left)
            else:
                repr += '()'
            
            if current.right:
                repr += _cur_parenthesis(current.right)
            else:
                repr += "()"
            
            repr += ')'
            
            return repr
        
        return _cur_parenthesis(self.root)
    
    
    def _parenthesis(self, current):
        repr = '(' + str(current.val)

        if current.left:
            lrepr = self._parenthesis(current.left)
        else:
            lrepr = "()"
        
        if current.right:
            rrepr = self._parenthesis(current.right)
        else:
            rrepr = "()"
        
        if lrepr < rrepr:
            repr += lrepr + rrepr + ')'
        else:
            repr += rrepr + lrepr + ')'
        
        return repr
    
            


    # What if i have 2 trees 
    # and i want to know if they have the same values
    # i must sort it first by making the values go from smallest to largest
    def add(self, values_lst, direction_lst):
        assert len(values_lst) == len(direction_lst)

        current = self.root
        # iterate on the path, all necessary nodes
        for i, val in enumerate(values_lst):
            if direction_lst[i] == 'L':
                if not current.left:
                    current.left = Node(values_lst[i])
                else:
                    assert current.left.val == values_lst[i]
                current = current.left
            else:
                if not current.right:
                    current.right = Node(values_lst[i])
                else:
                    assert current.right.val == values_lst[i]
                current = current.right




class Solution(object):
    def flip_Equiv(self, root1, root2):
        def _parenthesis(current):
            repr = '(' + str(current.val)

            if current.left:
                lrepr = _parenthesis(current.left)
            else:
                lrepr = "()"
            
            if current.right:
                rrepr = _parenthesis(current.right)
            else:
                rrepr = "()"
            
            if lrepr < rrepr:
                repr += lrepr + rrepr + ')'
            else:
                repr += rrepr + lrepr + ')'
            
            return repr

        first = _parenthesis(root1)
        second = _parenthesis(root2)

        return first == second
    
if __name__ == '__main__':
    tree = BinaryTree(1)
    tree.add([2, 4, 7], ['L', 'L', 'L'])
    tree.add([2, 4, 8], ['L', 'L', 'R'])
    tree.add([2, 5, 9], ['L', 'R', 'R'])
    tree.add([3, 6, 10], ['R', 'R', 'L'])

    print(tree.parenthesize())
    # (1(2(4(7()())(8()()))(5()(9()())))(3()(6(10()())())))
    print(Solution().flip_Equiv(tree.root.left, tree.root.right))


