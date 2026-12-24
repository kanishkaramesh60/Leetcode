class Solution:
    def mostFrequent(self, nums: list[int], key: int) -> int:
        d={}
        for i in range(1,len(nums)):
            if nums[i-1]==key:
                if nums[i] not in d:
                    d[nums[i]]=[]
                d[nums[i]].append(i)
        a=dict(sorted(d.items(),key=lambda x:(len(x[1]),-x[0]),reverse=True))
        b=list(a.keys())[0]
        return b