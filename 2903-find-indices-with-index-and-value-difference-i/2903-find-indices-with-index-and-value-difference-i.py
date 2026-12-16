class Solution:
    def findIndices(self, nums: List[int], indexDifference: int, valueDifference: int) -> List[int]:
        a=[-1,-1]
        for i in range(len(nums)):
            for j in range(i,len(nums)):
                if abs(i-j)>=indexDifference and abs(nums[i]-nums[j])>=valueDifference:
                    a[0]=i
                    a[1]=j
                    return a
        return a 