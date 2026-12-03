class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        a=[]
        for i in nums1:
            for j in range(len(nums2)):
                if i==nums2[j]:
                    found=False
                    for k in range(j+1,len(nums2)):
                        if nums2[k]>nums2[j]:
                            a.append(nums2[k])
                            found=True
                            break
                    if not found:
                        a.append(-1)
        return a            