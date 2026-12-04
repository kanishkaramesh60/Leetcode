class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans=[]
        ans.append([])
        for num in nums:
            n=len(ans)
            for i in range(n):
                temp=ans[i].copy()
                temp.append(num)
                ans.append(temp)
        return ans