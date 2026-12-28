class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map = Counter(nums)
        # print(freq_map)
        freq_arr = [[] for _ in range(len(nums) + 1)]

        res = []

        # build freq_arr bucket
        for num, freq in freq_map.items():
            freq_arr[freq].append(num)

        # print(freq_arr)
        # loop through buckets backward
        for i in range(len(freq_arr) - 1, -1, -1):
            # within each bucket
            for num in freq_arr[i]:
                if len(res) == k:
                    return res
                res.append(num)
                
        return res

