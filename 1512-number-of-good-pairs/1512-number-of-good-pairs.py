class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        a=[]
        c=0
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i]==nums[j]:
                    a.append((i,j))
                    c+=1
        print(a)
        return c