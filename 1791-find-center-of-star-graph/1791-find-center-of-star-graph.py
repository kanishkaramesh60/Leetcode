class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        a=[]
        for i in edges:
            a.append(i[0])
            a.append(i[1])
        for i in a:
            if a.count(i)==len(edges):
                return i