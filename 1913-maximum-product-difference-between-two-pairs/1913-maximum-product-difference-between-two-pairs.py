class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        nums.sort()
        a=nums[0]*nums[1]
        b=nums[-1]*nums[-2]
        return abs(a-b)
        #return abs((nums[0]*nums[1])-(nums[-1]*nums[-2]))
        #return m