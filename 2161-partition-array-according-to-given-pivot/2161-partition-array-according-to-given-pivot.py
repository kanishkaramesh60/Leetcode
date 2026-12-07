class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        a=[]
        b=[]
        c=[]
        for i in nums:
            if i<pivot:
                a.append(i)
            elif i>pivot:
                c.append(i)
            else:
                b.append(i)
        x=a+b+c
        return x