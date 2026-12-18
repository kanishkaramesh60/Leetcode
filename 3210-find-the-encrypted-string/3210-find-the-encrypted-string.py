class Solution:
    def getEncryptedString(self, s: str, k: int) -> str:
        k=k%len(s)
        print(k)
        b=""
        b+=s[k:]
        b+=s[:k]
        return b