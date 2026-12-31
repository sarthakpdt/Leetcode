class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        a,b=edges[0]
        if a in edges[1]:
            return a
        else:
            return b
        