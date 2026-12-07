class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        m=0
        for i in sentences:
            a=i.split()
            m=max(m,len(a))
        return m