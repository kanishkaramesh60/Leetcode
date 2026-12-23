class Solution:
    def maximumValue(self, strs: list[str]) -> int:
        m=0
        for i in strs:
            n=len(i)
            c=0
            for j in i:
                if j.isalpha():
                    m=max(m,len(i))
                    break
                else:
                    c+=1
            if c==n:
                m=max(m,int(i))
        return m