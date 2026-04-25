class Node:
    def __init__(self, data=None, left=None, right=None):
        self.val = data
        self.left = left
        self.right = right
        
    
class BinaryTree:
    def __init__(self, value):
        self.root = Node(value)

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

    #######################################



    def level_order_traversal(self):
        import collections
        nodes_queue = collections.deque()
        nodes_queue.append(self.root)
        level = 0

        while nodes_queue:
            print(f"\nLevel {level}: ", end='')
            sz = len(nodes_queue)

            for step in range(sz):
                current = nodes_queue.popleft()

                print(current.val, end=' ')
                
                if current.left:
                    nodes_queue.append(current.left)
                if current.right:
                    nodes_queue.append(current.right)
                
            level += 1

"""
if tree is 1, 2 3, 4 5 6, 7 8 9 10

then print 1, 3 2, 4 5 6, 10 9 8 7
"""
class Solution:
    def zigzagLevelOrder(self, root):
        #don't use reversing
        
        import collections
        nodes_queue = collections.deque()
        nodes_queue.append(root)
        level, forward_level = 0, True
        ans = []


        while nodes_queue:
            rows = []
           
            sz = len(nodes_queue)
            for step in range(sz):
                if forward_level:
                    current = nodes_queue.popleft()
                    rows.append(current.val)
                    
                    if current.left:
                        nodes_queue.append(current.left)
                    if current.right:
                        nodes_queue.append(current.right)
                
                else:
                    current = nodes_queue.pop()
                    rows.append(current.val)

                    if current.right:
                        nodes_queue.appendleft(current.right)
                    if current.left:
                        nodes_queue.appendleft(current.left)
            
            level, forward_level = level+1, not forward_level
            ans.append(rows)

        
        return ans
    



if __name__ == "__main__":
    tree = BinaryTree(1)
    tree.add([2, 4, 8], ['L', 'L', 'L'])
    tree.add([2, 4, 9], ['L', 'L', 'R'])
    tree.add([2, 5, 10], ['L', 'R', 'L'])
    tree.add([2, 5, 11], ['L', 'R', 'R'])

    tree.add([3, 6, 12], ['R', 'L', 'L'])
    tree.add([3, 6, 13], ['R', 'L', 'R'])
    tree.add([3, 7, 14], ['R', 'R', 'L'])
    tree.add([3, 7, 15], ['R', 'R', 'R'])

    #tree.level_order_traversal()

    sol = Solution()
    print(sol.zigzagLevelOrder(tree.root))