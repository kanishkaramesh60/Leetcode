class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        a=heights.copy()
        a.sort(reverse=True)
        b={}
        for i in range(len(names)):
            b[heights[i]]=names[i]
        s=sorted(b.items(),reverse=True)
        c=[]
        for key,value in s:
            c.append(value)
        return c