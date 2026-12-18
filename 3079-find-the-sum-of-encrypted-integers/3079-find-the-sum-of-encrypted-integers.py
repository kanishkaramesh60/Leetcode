class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        c=0
        for i in nums:
            s=str(i)
            m=max(list(map(int,s)))
            b=""
            for j in range(len(s)):
                if s[j]!=m:
                    b+=str(m)
                else:
                    b+=s[j]
            print(b) 
            c+=int(b)  
        return c