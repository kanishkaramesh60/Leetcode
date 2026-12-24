class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        while k!=0:
            m=max(gifts)
            i=gifts.index(m)
            gifts[i]=int(m**0.5)
            k-=1
        return sum(gifts)