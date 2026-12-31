class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        d={}
        for i in edges:
            for j in i:
                d[j]=d.get(j,0)+1
        d=dict(sorted(d.items(),key=lambda x:x[1]))
        i=0
        for k,v in d.items():
            if i==0:
                if v==len(edges):
                    return k
            else:
                return -1