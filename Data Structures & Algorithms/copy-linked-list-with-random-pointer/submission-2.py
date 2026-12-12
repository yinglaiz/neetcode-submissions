"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        oldtonew = {None : None}
        point = head
        while point:
            oldtonew[point] = Node(point.val)
            point = point.next
        point = head
        while point:
            copy = oldtonew[point]
            copy.next = oldtonew[point.next]
            copy.random = oldtonew[point.random]
            point = point.next
        return oldtonew[head]