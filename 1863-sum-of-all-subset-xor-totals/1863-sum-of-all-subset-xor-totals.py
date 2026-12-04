class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        ans=[[]]
        for num in nums:
            n=len(ans)
            for i in range(n):
                temp=ans[i].copy()
                temp.append(num)
                ans.append(temp)
        ans.pop(0)
        sum=0
        for i in ans:
            b=0
            for j in i:
                b^=j
            sum+=b
        return sum