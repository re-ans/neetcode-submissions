class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        maps = defaultdict(int)
        max_freq = 0
        best_length = 0

        for r in range(len(s)):
            maps[s[r]] += 1
            max_freq = max(max_freq, maps[s[r]])

            if (r - l + 1) - max_freq > k:
                maps[s[l]] -= 1
                l += 1

            best_length = max(r - l + 1, best_length)
        
        return best_length




