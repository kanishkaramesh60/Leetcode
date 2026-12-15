class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        nums.sort()
        m=abs((nums[0]*nums[1])-(nums[-1]*nums[-2]))
        print(m)
        return m