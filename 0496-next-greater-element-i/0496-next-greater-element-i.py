class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack=[]
        dic={}
        for i in nums2:
            while stack and i>stack[-1]:
                x=stack.pop()
                dic[x]=i
            stack.append(i)
        for i in stack:
            dic[i]=-1
        ans=[]
        for i in nums1:
            ans.append(dic[i])
        return ans