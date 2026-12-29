class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                top_idx = stack.pop()
                # curr day - top of stack
                res[top_idx] = i - top_idx
                
            stack.append(i)
        
        return res
