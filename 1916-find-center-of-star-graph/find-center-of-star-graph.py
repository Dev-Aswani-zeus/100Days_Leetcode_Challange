class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        for i in range(len(edges[0])):
            if edges[0][i] == edges[1][0] or edges[0][i] == edges[1][1]:
                return edges[0][i]