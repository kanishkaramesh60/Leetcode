class Solution:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        a=[]
        for key,value in d.items():
            if value==2:
                a.append(key)
        if len(a)==1:
            return a[0]
        elif len(a)==0:
            return 0
        else:
            c=0
            for i in range(len(a)):
                c^=a[i]
            return c
        