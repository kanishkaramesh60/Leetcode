class Solution:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        a=[]
        for i in range(0,len(nums),2):
            s=nums[i]
            for j in range(s):
                a.append(nums[i+1])
        return a