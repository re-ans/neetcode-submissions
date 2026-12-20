class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        maps1 = Counter(s)
        maps2 = Counter(t)

        return maps1 == maps2