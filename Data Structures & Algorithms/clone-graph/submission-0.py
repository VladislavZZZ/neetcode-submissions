"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        clones = dict()
        def dfs(curNode):
            if curNode in clones:
                return clones[curNode]
            copy = Node(curNode.val)
            clones[curNode] = copy
            for node in curNode.neighbors:
                copy.neighbors.append(dfs(node))
            return copy
        return dfs(node)

