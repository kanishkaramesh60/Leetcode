class Solution:
    def mostFrequent(self, nums: list[int], key: int) -> int:
        d={}
        for i in range(1,len(nums)):
            if nums[i-1]==key:
                d[nums[i]]=d.get(nums[i],0)+1
        a=dict(sorted(d.items(),key=lambda x:x[1],reverse=True))
        b=list(a.keys())[0]
        return b