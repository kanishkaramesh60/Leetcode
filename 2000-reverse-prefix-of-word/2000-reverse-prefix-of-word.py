class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        c=-1
        for i in range(len(word)):
            if word[i]==ch:
                c=i
                break
        a=word[:c+1]
        a=a[::-1]
        a+=word[c+1:]
        return a