class Solution:
    def minElement(self, nums: List[int]) -> int:
        a=[]
        for i in nums:
            b=str(i)
            s=0
            for j in b:
                s+=int(j)
            a.append(s)
        return min(a)