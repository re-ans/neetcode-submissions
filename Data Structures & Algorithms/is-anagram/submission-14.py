class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        maps1 = [0] * 26
        maps2 = [0] * 26
        
        if len(s) != len(t):
            return False
        
        for i in range(len(s)):
            # print(ord(s[i]), ord('a'))
            maps1[ord(s[i]) - ord('a')] += 1
            maps2[ord(t[i]) - ord('a')] += 1
        
        # print(maps1, maps2)
        return maps1 == maps2