class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # {value : index}
        seen = {}

        for i in range(len(nums)):
            comp = target - nums[i]

            if comp in seen:
                return [seen[comp], i]
            
            seen[nums[i]] = i
        
        return [0, 0]
            


