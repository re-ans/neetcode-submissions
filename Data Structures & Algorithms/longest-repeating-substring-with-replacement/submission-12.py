class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        maps = defaultdict(int)
        max_freq = 0
        res = 0

        for r in range(len(s)):
            maps[s[r]] += 1
            max_freq = max(max_freq, maps[s[r]])

            while (r - l + 1) - max_freq > k:
                maps[s[l]] -= 1
                l += 1
            
            res = max((r - l + 1), res)
        
        return res
