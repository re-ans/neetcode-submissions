class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # if strs is None:
        #     return [[""]]
        
        # {char_count : [s1, s2, s3]}

        maps = defaultdict(list)

        for s in strs:
            curr_count = [0] * 26
            for i in range(len(s)):
                curr_count[ord(s[i]) - ord('a')] += 1

            maps[tuple(curr_count)].append(s)


        return list(maps.values())
